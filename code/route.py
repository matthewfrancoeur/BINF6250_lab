#from route_class.py import route

import networkx as nx
import osmnx as ox
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd 
import random

def main(origin, length, depth, nodes, edges):
    
    # initialize
    route_objects = []
    
    length = length
    buffer = length * 0.1
    length_bounds = (length - buffer, length + buffer)

    for i in range(len(depth)):
        traverse_graph(origin, nodes, edges, length_bounds)


def meter_to_miles(edges_df):
    edges_df['length'] = edges_df['length']/1609.34
    return(edges_df)

def traverse_graph(origin, nodes, edges, length_bounds):
    
    route = []
    terrain = {}

    total_miles = 0

    route.append(origin)

    last_node = None
    current_node = origin

    while ((current_node != origin) and (length_bounds[0] < total_miles < length_bounds[1])):
        if total_miles > length_bounds[1]:
            return(None)
        next_nodes_list = edges.loc[current_node].index.get_level_values(0).unique().to_list()
        next_node = random.choice(next_nodes_list) # make this so it can't chose the last node either (unless only option)
        edges_to_next_node_df = edges[current_node, next_node]
        edge = choose_optimal_edge(edges_to_next_node_df)
        
def choose_optimal_edge(edges_df):
    prefered_types = ["footway", "path", "living_street", "steps"]
    edges_df["highway"]

def optimal_route(route_list):
    pass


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

