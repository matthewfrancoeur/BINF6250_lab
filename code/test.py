import pytest
import osmnx as ox
from route import *

# load test data
filepath = "../data/portland_test.graphml"
G_proj_simple = ox.io.load_graphml(filepath)

# 5 miles = 8046.72 meters
def test_miles_to_meters():
    miles = miles_to_meters(5)
    assert miles == 8046.72

# test a real intersection (connected nodes > 2)
def test_is_intersection_yes():
    intersection = is_intersection(97, G_proj_simple)
    assert intersection == True

# test a node that is not an intersection (connected nodes <=2)
def test_is_intersection_no():
    intersection = is_intersection(260, G_proj_simple)
    assert intersection == False

# 3 edges between these nodes, 1 is not optimal and should not be chosen (edge 0)
# terrain_good should be true
def test_choose_optimal_edge_mix():
    edge, length_meters, terrain_type_good = choose_optimal_edge(G_proj_simple[163][165])
    assert edge in [1, 2]
    assert length_meters in [97.55405346262994, 91.38634781659353]
    assert terrain_type_good == True

# 2 edges between these nodes, both are not optimal and thus either can be chosen 
# terrain_good should be
def test_choose_optimal_edge_bad():
    edge, length_meters, terrain_type_good = choose_optimal_edge(G_proj_simple[38][39])
    assert edge in [0, 1]
    assert length_meters in [173.90394046053382, 126.43685096379762]
    assert terrain_type_good == False

# edge example with multiple road type annotations
def test_road_types_list():
    road_set = road_types(G_proj_simple[30][31][2])
    assert road_set == {"residential", "service"}

# eedge example with one road type annotations
def test_road_types_string():
    road_set = road_types(G_proj_simple[0][1][0])
    assert road_set == {"residential"}

if __name__ == "__main__":
    pytest.main([__file__])

