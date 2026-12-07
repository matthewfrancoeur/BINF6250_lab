import networkx as nx
import osmnx as ox
import geopandas as gpd
import matplotlib.pyplot as plt
import random

def main(graph, origin, length_miles, depth):
    
    # initialize
    routes_found = 0

    best_route = None
    best_route_score = 0
    best_route_length = 0

    worst_route = None
    worst_route_score = 1000000
    worst_route_length = 0
    
    length_meters = miles_to_meters(length_miles)
    buffer = length_meters * 0.1
    length_bounds = (length_meters - buffer, length_meters + buffer)

    for i in range(depth):
        route_tuple= traverse_graph(graph, origin, length_bounds)
        if route_tuple != None:

            routes_found = routes_found + 1

            route_score = route_tuple[2]["good"]/route_tuple[3]

            if route_score > best_route_score:
                best_route = route_tuple[0]
                best_route_length = meters_to_miles(route_tuple[1])
                best_route_score = route_score

            if route_score < worst_route_score:
                worst_route = route_tuple[0]
                worst_route_length = meters_to_miles(route_tuple[1])
                worst_route_score = route_score

    print(f"{routes_found} successful routes found")

    return(best_route, best_route_length, best_route_score, worst_route, worst_route_length, worst_route_score)


def miles_to_meters(length_miles):
    length_meters = length_miles * 1609.34
    return(length_meters)

def meters_to_miles(length_meters):
    length_miles = length_meters/1609.34
    return(length_miles)

def traverse_graph(graph, origin, length_bounds):
    
    route = []
    terrain = {"good":0, "bad":0}
    nodes = 0
    total_meters = 0

    last_node = None
    current_node = origin

    while (not((current_node == origin) and (length_bounds[0] < total_meters < length_bounds[1]))):
        if total_meters > length_bounds[1]:
            return(None)
        next_nodes_list = list(graph.neighbors(current_node))

        if (len(next_nodes_list) > 1) and (last_node != None):
            next_nodes_list.remove(last_node)

        next_node = random.choice(next_nodes_list) 

        nodes = nodes + 1

        static_edges_to_next_node_dict = graph.adj[current_node][next_node]
        edge, length_meters, terrain_type_good = choose_optimal_edge(static_edges_to_next_node_dict)

        total_meters = total_meters + length_meters
        
        edge_traversed = (current_node, next_node, edge)
        route.append(edge_traversed)

        if terrain_type_good:
            terrain["good"] = terrain["good"] + length_meters
        else:
            terrain["bad"] = terrain["bad"] + length_meters

        last_node = current_node

        current_node = next_node

    return((route, total_meters, terrain, nodes))

        
def choose_optimal_edge(static_edges_dict):

    prefered_types_set = {"footway", "path", "living_street", "steps"}

    terrain_type_good = True

    preferred_edges_dict = {}
    
    for key, data in static_edges_dict.items():
        if (road_types(data) & prefered_types_set):
            preferred_edges_dict[key] = data

    if len(preferred_edges_dict) == 0:
        for key, data in static_edges_dict.items():
            preferred_edges_dict[key] = data
        terrain_type_good = False

    edge = random.choice(list(preferred_edges_dict))

    length_meters = preferred_edges_dict[edge]['length']

    return(edge, length_meters, terrain_type_good)

    
def road_types(data):
    road_type = data["highway"]
    
    if isinstance(road_type, list):
        return(set(road_type))
    else:
        return({road_type})


# traverse_graph(start, length, data)
#     define start position (start)
#     define distance traveled (0)
#     define end condition (range(length) +/- some threshold)
#     define route (list of nodes)
#     while (node != start AND distance traveled not in end condtion) AND distance traveled < end condition
#         next node is random node chosen from current nodes connceted nodes
#         distance traveled is distance traveled + length of connecting edge length
#         append next node to return list of nodes
#         iterations = iterations + 1
#     if node == start and distance traveled in end condtion 
#         return(route, distance traveled)
#     else
#         return(None)

