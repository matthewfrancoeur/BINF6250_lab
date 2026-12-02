import networkx as nx
import osmnx as ox
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd 

# code adapted from osmnx official examples guide https://github.com/gboeing/osmnx-examples/tree/main/notebooks
# (01-overview-osmnx.ipynb)

# download/model a street network for some city then visualize it
ox.settings.bidirectional_network_types.append("walk")
bbox = -70.25937, 43.65918, -70.23808, 43.67464

G = ox.graph.graph_from_bbox(bbox, network_type="walk")


# (04-simplify-graph-consoladate-nodes.ipynb)

# get a GeoSeries of consolidated intersections
G_proj = ox.projection.project_graph(G)

# consolidate intersections and rebuild graph topology
# this reconnects edge geometries to the new consolidated nodes
G2 = ox.simplification.consolidate_intersections(
    G_proj,
    rebuild_graph=True,
    tolerance=15,
    dead_ends=False,
)

# (05-save-load-networks.ipynb)

# save/load graph as a graphml file: this is the best way to save your model
# for subsequent work later

print(type(G2))

filepath = "./data/portland_test.graphml"
ox.io.save_graphml(G2, filepath)
