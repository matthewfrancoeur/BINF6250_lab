import osmnx as ox

##### USER PARAMETERS #####

city_name = None # change to string of form "City Name, State, USA", if not changed -> default to section of downtown Portland, ME
filepath = "./data/portland_test.graphml" # change to name and location of your choosing, default -> /data directory repo root (create if needed)

###########################

# custimize code as needed, additional graph download options availible from official osmnx documentation (https://osmnx.readthedocs.io/en/stable/user-reference.html)

# code adapted from osmnx official examples guide https://github.com/gboeing/osmnx-examples/tree/main/notebooks
# (00-osmnx-features-demo.ipynb, 01-overview-osmnx.ipynb, 04-simplify-graph-consoladate-nodes.ipynb), and 05-save-load-networks.ipynb)

# configure settings to biderectional
ox.settings.bidirectional_network_types.append("walk")

# download 
if city_name == None:
    # set area to be downloaded
    bbox = -70.25937, 43.65918, -70.23808, 43.67464

    # download G (MultiDiGraph) 
    G = ox.graph.graph_from_bbox(bbox, network_type="walk")

else:
    # get graph of specified city
    G = ox.graph.graph_from_place(city_name, network_type="walk")


# "flatten" graph geometries 3D (globe) -> 2D (map)
G_proj = ox.projection.project_graph(G)

# simplify graph by consolidating nearby nodes
G_proj_simple = ox.simplification.consolidate_intersections(
    G_proj,
    rebuild_graph=True,
    tolerance=15,
    dead_ends=False,
)

# save graph to .graphml 
filepath = "./data/portland_test.graphml"
ox.io.save_graphml(G_proj_simple, filepath)
