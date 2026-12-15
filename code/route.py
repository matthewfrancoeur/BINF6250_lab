import random
import osmnx as ox
from shapely.geometry import Point
from route_class import *

def main(graph, origin, length_miles, depth, buffer = 0.1, padded = False, store = 10):

    # INITIALIZE
    routes_found = 0
    routes_obj_list = [] 

    # calculate route length in meters (used by data)
    length_meters = miles_to_meters(float(length_miles))

    # trim graph to nodes within resonable % of total route length (beyond this the route could never return)
    # prevents exploring nodes a route could never or rarely succesfully return from
    graph = graph_trim(graph, origin, length_meters)

    # calculate route length buffer
    buffer_length = length_meters * buffer
    length_bounds = (length_meters - buffer_length, length_meters + buffer_length)

    # ITERATE
    for i in range(depth):

        # attempt to find a route (returned as route object if found, None if not)
        route_obj = traverse_graph(graph, origin, length_bounds, padded)

        # if route found
        if route_obj != None:

            # add one to route count
            routes_found = routes_found + 1

            # normal run
            if isinstance(store, int):

                # store first 10 routes, sort them
                if len(routes_obj_list) < store:
                    routes_obj_list.append(route_obj)
                    routes_obj_list.sort(reverse = True)

                # once over 10 successful routes, only store a new one if it has a better score than the 10th stored route (lowest score), remove that route
                else:
                    last_place_route = routes_obj_list[-1]
                    if route_obj.score > last_place_route.score:
                        routes_obj_list[-1] = route_obj
                        routes_obj_list.sort(reverse = True)

            # test run for best vs rest comparison, store all routes
            elif store == "all":
                routes_obj_list.append(route_obj)


    # TERMINATE

    # report number of routes found
    print(f"{routes_found} successful routes found")

    # return top 10 routes
    return(routes_obj_list)


def traverse_graph(graph, origin: int, length_bounds: tuple[int, int], padded: bool):
    """Depth-first search route finding function. Each call is one attempt to find a successful route. Returns object of route class.

    Args:
        graph (MultiDiGraph): dict-of-dict-of-dict-of-dict structre
        origin (int): starting node
        lengt_bounds (tuple[int, int]): buffer range of lengths around the user specified length that the final route can be
        padded (bool): default False, if True origin's neighboring nodes are considered valid end nodes

    Returns:
        route_obj (route): object of the class route
    """

    # create empty data structures that define route class
    route = []
    terrain = {"good":0, "bad":0}
    nodes = 0
    total_meters = 0

    # where you were and where you are 
    last_node = None
    current_node = origin

    # find origin's neighboring nodes to set as end nodes
    if padded == True:
        origin_neighbors = list(graph.adj[origin])
        origin_neighbors.append(origin)
        end_nodes = origin_neighbors
    else:
        end_nodes = [origin]

    # while current node is not a valid end node and the total length of the route is not within the desired route length 
    while (not((current_node in end_nodes) and (length_bounds[0] < total_meters < length_bounds[1]))):
        
        # if rotue length is greater than desired route length then this route is not successful, return none
        if total_meters > length_bounds[1]:
            return(None)

        # get a list of nodes neighboring the current node as potential next nodes
        next_nodes_list = list(graph.neighbors(current_node))

        # if this isn't the first node and if there is more than one potential next node, remove the last node from potential next nodes (backtrack pervention)
        if (len(next_nodes_list) > 1) and (last_node != None):
            next_nodes_list.remove(last_node)

        # chose random next node to go to and iterate nodes traversed
        next_node = random.choice(next_nodes_list) 
        
        # check if current node is an intersection (3+ connected nodes, < 2 means nodes are in a line)
        if is_intersection(current_node, graph):
            nodes = nodes + 1

        # get dict of {edges: {edge_data_dict}} for edges connecting current node and next node
        # using choose_optimal_edge() with {edge_data_dict}, select a desirable edge type between the two nodes if possible
        static_edges_to_next_node_dict = graph.adj[current_node][next_node]
        edge, length_meters, terrain_type_good = choose_optimal_edge(static_edges_to_next_node_dict)

        # increment route meter count
        total_meters = total_meters + length_meters
        
        # build edge tuple of edge traversed, add to route list
        edge_traversed = (current_node, next_node, edge)
        route.append(edge_traversed)

        # add length to terrain type dictionary, keeps track of how much distance is traveled on preferable terrain (used for route scoring)
        if terrain_type_good:
            terrain["good"] = terrain["good"] + length_meters
        else:
            terrain["bad"] = terrain["bad"] + length_meters

        # update nodes
        last_node = current_node
        current_node = next_node

    # create and return route object
    route_obj = Route(route, total_meters, terrain, nodes)

    return(route_obj)

def graph_trim(graph, origin: int, length_meters: float):
    """Trim graph to just those nodes within 35% the route length from the origin

    Create a circle of the correct length with center at coordinates of origin, trim to points in the circle. Routes traversing nodes beyond 1/2 the route length 
    from the origin could never return. Set to 0.35 because trimming is done based on linear distance. Give 15% buffer for real world road travel. 

    Args:
        graph (MultiDiGraph): dict-of-dict-of-dict-of-dict structre
        origin (int): starting node
        length_meters (float): length of route in meters

    Returns:
        graph_trimmed (MultiDiGraph): dict-of-dict-of-dict-of-dict structre, nodes trimmed by distance

    """

    # get coordinates
    x = graph.nodes[origin]["x"]
    y = graph.nodes[origin]["y"]

    # build circle
    circle = Point(x, y).buffer(length_meters * 0.4)

    # trim and return
    graph_trim = ox.truncate.truncate_graph_polygon(graph, circle)

    return(graph_trim)


def is_intersection(node: int, graph) -> bool:
    """Check wether current node is an intersection, return True if it is. Nodes with > 2 connected nodes are determined to be intersections

    Args:
        node (int): int representing a node on a MultiDiGraph
        graph (MultiDiGraph): graph the node is in

    Returns:
        intersection (bool): True or False value telling if node is an intersection.
    """
    intersection = True

    if len(list(graph.neighbors(node))) <= 2:
        intersection = False

    return(intersection)


def miles_to_meters(length_miles: float) -> float:
    """Convert miles to meters
    
    Args:
        lenght_miles (float): length in miles

    Returns:
        length_meters (float): length in meters
    """
    length_meters = length_miles * 1609.344
    return(length_meters)

   
def choose_optimal_edge(static_edges_dict: dict) -> tuple[int, float, bool]:
    """Chose a preferable edge (if availible) between the two nodes. 

    Goes through all edges between two nodes and creates a dictionary of preferred edges they share. If no edges are preferred, all edges are said to be preferred. 
    A random edge is then slected to return, along with its length and wether it was of the preferred type. 

    Note: static_edges_dict is a dict-of-dict-like structure, outer level is read only
    
    Args:
        static_edges_dict (networkx.classes.coreviews.AtlasView): read-only dict of dicts showing the edges (and their coressponding data) between the two specified nodes

    Returns:
        tuple(edge(int, length_meters(float), terrain_type_good(bool)): the choosen edge, its length, and wether it is of a preferred terrain type
    """

    # create preferred terrain types set, default return terrain type, and empty dictionary of preferred edges
    preferred_types_set = {"footway", "path", "living_street", "steps"}

    terrain_type_good = True

    preferred_edges_dict = {}
    
    # for each possible edge, extract a set containing its terrain type annotations from its data using road_types(). 
    # if there is any overlap between this set and the preferred type set, add it and its data to preferred edges dict
    for key, data in static_edges_dict.items():
        if (road_types(data) & preferred_types_set):
            preferred_edges_dict[key] = data

    # if there are no preferred edges, assign preferred edges dict to all edges and set return terrain_type_good to false
    if len(preferred_edges_dict) == 0:
        preferred_edges_dict = static_edges_dict
        terrain_type_good = False

    # chose a random edge
    edge = random.choice(list(preferred_edges_dict))

    length_meters = preferred_edges_dict[edge]['length']

    return((edge, length_meters, terrain_type_good))

    
def road_types(data: dict) -> set:
    """Creates a set containing terrain type annotations from a given edge
    
    Args:
        data (dict): contains specifed keys, including "highway" wich gives information about the road

    Returns
        road_type (set): a set of road type annotations for a give edge
    """
    
    # get annotations (list of strings or string)
    road_type = data["highway"]
    
    # if list, make it a set (of multiple strings)
    if isinstance(road_type, list):
        return(set(road_type))
    
    # if string, make it a set (of one string)
    else:
        return({road_type})
