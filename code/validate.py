from route import *

# open test data
filepath = "../data/portland_test.graphml"
G_proj_simple = ox.io.load_graphml(filepath)

# run code, find 4 mile routes starting from middle of downtown Portland, ME
route_list = main(G_proj_simple, 142, 4, 100000, store = "all")

# quantify all routes according to fraction of route with favorable terrain
sum_fraction_favorable = 0
sum_nodes = 0 
sum_score = 0
for route in route_list:
    sum_fraction_favorable = sum_fraction_favorable + route.fraction_favorable
    sum_nodes = sum_nodes + route.num_nodes
    sum_score = sum_score + route.score

average_fraction_favorable = sum_fraction_favorable/len(route_list)
average_nodes = sum_nodes/len(route_list)
average_score = sum_score/len(route_list)

print(f"{len(route_list)} routes successful: \n \
    Average fraction favorable {average_fraction_favorable} \n \
    Average number of nodes: {average_nodes} \n \
    Average route score: {average_score} favorable meters traveled/node \n")

# quantify best route
route_list.sort(reverse = True)
best_route = route_list[0]

print(f"Best route: \n \
    Fraction favorable {best_route.fraction_favorable} \n \
    Number of nodes: {best_route.num_nodes} \n \
    Route score: {best_route.score} favorable meters traveled/node \n")

