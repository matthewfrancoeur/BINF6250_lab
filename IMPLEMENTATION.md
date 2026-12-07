## Project Snapshot
This project is intended to create a free recreational route finder for running and walking. It attempts to provide "enjoyable" routes that limit street crossings and favor travel through pedestrian-dedicated spaces. It uses a depth-first search (DFS) algorithm to find successful routes according to a user specified start node, route length (miles) and search depth (iterations). Successful routes are then assessed  based on their quality of terrain and the number of intersections (nodes) they cross. Using a "test" dataset that is a portion of downtown Portland, Maine, I have a preliminary version of the program running. Currently, the program returns the best and worst route it has found. While returning the worst route is not useful for the final product, it allows me to see if my route assessment criteria are behaving as intended. While improvements and testing are still needed, the program appears to be functioning as intended.

## Major Dependencies
See environment.yaml for full environment specifications:  
OSMnx (Boeing, 2025)  
NetworX (Hagberg et al., 2008)  
GeoPandas  (Fleischmann et al., 2026)  
Matplotlib (Hunter, 2007)  

## What Is Implemented
From my CONCEPT.md pseudocode, all functions are implemented and have similar functionality to what was outlined. That being said, some major changes did occur. For example, count_edge_type() was meant to iterate through a completed route, chose the “best” (most pedestrian friendly) edge to travel between each node, and then return a summary of the terrain types traversed by the route. Instead, choose_optimal_edge() is called while a route is being created. This function chooses a pedestrian friendly edge between the current node and the selected next node (if one exists), and then updates a dictionary of that route’s terrain type split into “good”:length and “bad”:length. This prevents iterating through every route again after it is created. traverse_graph() is largely implemented as specified, with each call being one try to find a successful route. Finally, the main() driver function is implemented as main(). The biggest change here in main() is that instead of storing every route, just the best and worst routes are retained.    

While most of the essence of the functions is retained from the pseudocode, many details were changes. This was due to my pseudocode being unpolished, in addition to not knowing exactly how everything would fit together. For example, I originally though my routes would be a list of nodes (which is a valid way to define them), however, I ended up using a list of edges (tuples). This is because when you graph a list of nodes, they are connected by the shortest path between them. With my DFS algorithm on pedestrian data, often the edge traveled between nodes is not the shortest path between them. Therefore, I switched to routes defined by edges. I also added in a number of additional helper functions.  

## Prototype Demo Description
Two prototype runs can be seen in route_finder.ipynb. This section will refer to the one labeled “more ideal case” in the comments. The notebook expects a file matching the path “"./data/portland_test.graphml", which can be downloaded using the instructions in /data/README.md and the get_graph.py script. The produced output is the routes mapped in the notebook. The program currently produces two routes, a best route and a worst route. The best route is visualized in blue, and the worst route in red.  

The visualized test run starts from node 163 on the graph and is set to a length of 5 miles. As, mentioned in CONCEPT.md, this test is based on my own knowledge of the area. Node 163 sits at the interface of the downtown area of the city and a park. The park spans the top right boarder of the visualized graph, while the city is pretty much everything else. I hoped the best route recommended from this starting node would traverse this park and largely stay away from this city. The test ended up being successful, with the best route (blue) going through the park, and the worst (red) route going through the city. 

## Data Documentation
The data used in this test if from OpenStreetMap (OpenStreetMap contributors, 2017). OpenStreetMap contains free, open-access geography data from across the globe. It is imported and processed into the final graph used here through the package OSMnx (Boeing, 2025).   

In terms of processing beyond the defaults of OSMnx (Boeing, 2025), the raw data is first projected. This converts spherical geographic measurements into standard meters. Next, the graph is simplified. This step takes any nodes within 15 meters of each other and consolidates them into one. This prevents busyness at complex intersections, and is intended to create graph were one node reflects what a person would consider one intersection.   

I am currently considering the graph “ground truth”. There are some parts of the test graph that still confuse me. Like why certain nodes exist or why one node is connected to another, however, I am assuming everything is correct and building my program based on it.  

## Initial Observations
My initial observations are positive. The algorithm can consistently return routes like those shown in the notebook. That said, the one shown is a cherry-picked result that very clearly shows what I want. For that reason, I included another run of the same code, showing a less exemplary case. This is seen below labeled “less ideal case” in the comments.  

I also played around a good amount with different route lengths and search depths. One surprising result I found is that higher search depth did not always give better results. This is because with greater depth the program could find a “best” route that was essentially traversing the same few “best” edges a lot of times, which usually doesn’t make for an enjoyable route. The main restriction I have on edges traversed is the program tries not to go back where it came from unless it is the only option. To remedy the looping problem, it might be good to restrict the number of times a route can go between the same two nodes, which is something I had previously considered but didn’t implement.   

Preliminary performance seems acceptable. 100,000 iterations looking for 5-mile routes takes about 30 seconds and usually gives an adequate result. Increasing the depth and the length of route both increase this time. 1,000,000 iterations of the same length takes around 5 minutes (10x), while the 100,000 iterations of a 10 mile route took around 1 minute (2x). Experimentally, I would assume this means the complexity is O(Iterations x Length)

## Reflection on Changes and Challenges
In addition to the changes specified in the implementation section, another major change in the actual code vs the pseudocode is what data the program uses. OSMnx constructs a MultiDiGraph, which is a data structure from the NetworkX package (Hagberg et al., 2008). This structure is dictionary-like and stores nodes, edges, and accompanying data. Originally I was going to convert the nodes and edges to GeoPandas  (Fleischmann et al., 2026) data frames  and then traverse the graph by querying these structures. However, after consulting with Claude (Anthropic, 2026), the cleaner way of using the actual graph structure and built-in functions like graph.neighbors(node) and graph.adj(node) was used. 
The key challenge of this project so far has been the data. The actual DFS algorithm is simple, the challenge has been creating a DFS algorithm that works on this data. For this I found Claude (Anthropic, 2026) to be very helpful.

## Next Steps
I want to make the program more user friendly. I want users to be able to run it with specific flags according to their specific desires. These flags will relate to a few features I hope to add. First, I want to have an option for customizing what is considered a successful route. Currently a route is successful if it makes it back to the start node within a 10% buffer of the users specified route length. I would like this buffer to be customizable. Additionally, I want the user to be able to have an option where nodes adjacent to the start node are considered successful end nodes, which will help increase the number of successful routes found on bigger graphs and with longer routes. Finally, I want to trim the graph each time the program is run according to the user’s start node and route length. Nodes farther than half the route length away from the start node can be removed, as routes traversing them would never be able to successfully return to the start node. This will also increase route finding success. 

## References, AI Appendix, Acknowledgments
### AI Appendix
**Description/Prompts:**  
Claude (Sonnet 5.5) was used for the completion of this assignment.   

*Explaining:* I used it to explain OpenStreetMap data in general as well as apparent issues in my test graph. Additionally, it was used to understand what state my data was in (projected/unprojected) after simplification, and to explain an indexing warning message.   

*Coding:* conceptualizing and implementing (generating) in the context of this project:
-autoreloading imported functions   
-routes specified by edges rather than nodes   
-graph.nodes() and graph.adj() for graph traversal and data access  
-road_type() function and subsequent set operations for filtering to preferable edges  
-anti-backtracking code 


**Justification:**   
Increased my efficiency and understanding as well as the efficiency of the code. 

### References
1. Anthropic. (2026). OSMnx depth-first route finding issue—Claude [Generative AI chat]. Sonnet 5.5. https://claude.ai/chat/848d6a7d-30ea-4c13-a3d4-8066775a9528
2. Boeing, G. (2025). Modeling and Analyzing Urban Networks and Amenities With OSMnx. Geographical Analysis, 57(4), 567–577. https://doi.org/10.1111/gean.70009  
3. Fleischmann, M., Van den Bossche, J., Jordahl, K., Richards, M. J., McBride, J., Wasserman, J., Ward, B., & Wolf, L. J. (2026). GeoPandas: Fundamental data structures for vector spatial data in Python. Computers, Environment and Urban Systems, 130, 102495. https://doi.org/10.1016/j.compenvurbsys.2026.102495 
4. Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring Network Structure, Dynamics, and Function using NetworkX. Python in Science Conference. https://doi.org/10.25080/TCWV9851 
5. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering, 9(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
6. OpenStreetMap contributors. (2017). Planet dump retrieved from https://planet.osm.org  


### Acknowledgments  
Map data copyrighted OpenStreetMap contributors and available from https://www.openstreetmap.org
