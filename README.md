# Recreational Route Finder

## Summary
This program uses a depth-first search (DFS) algorithm to find enjoyable routes for pedestrian recreating. It does this by traversing an imported map of pedestrian accessible terrain gatherd from OpenStreetMap (OpenStreetMap contributors, 2017). Data is imported using OSMnx (Boeing, 2025), which creates a MultiDiGraph as defined by the NetwrokX package (Hagberg et al., 2008). Users specify a starting location (node) and a distance to travel (miles). The search is random, and successful routes are defined by those which make it back to the starting node within a certain tolerance of the specified route length. The user also specifies a search depth (iterations), which is the number of times the program tries to find a route. Successful routes are also given a desirability score based on the length of pedestrian-exclusive (non-car) terrain they include (i.e paths), and the number of intersections they traverse. By default, the top 10 highest scoring routes are returned and can be visualized by the user. 

## Route Scoring
Pedestrian-exclusive is defined as edges in the graph with any of the following annotations: "footway", "path", "living_street", and "steps". The length of distance traveled on these edges is then dived by the number of intersections to calculate a route score. The units of the score are pedestrian-exclusive meters of route per intersection. While the units are not particularly important programmatically, they provide a good way of conceptualizing what the algorithm is doing. It’s trying to find routes away from streets and sidewalks (low pedestrian exclusive terrain, high intersection) and instead bring users to parks and pathways (high pedestrian exclusive terrain, low intersections. 

## Setup
### Major Dependencies

|Software| Version| Citation| 
|--------|--------|---------|
|Python | 3.15.2|           |
|OSMnx |2.1.1 |(Boeing, 2025)
|NetworkX |3.7 |(Hagberg et al., 2008)|
|GeoPandas |1.2.0 |(Fleischmann et al., 2026)|
|Matplotlib |3.11.2 |(Hunter, 2007)|
|Contextily |1.7.1 |(Arribas-Bel, 2026)|
|Shapely |2.2.0 |(Gillies, 2026)|

### Environment
To create a working environment using a conda/mamba package manager, download the environment.yaml file and run the following code:
```
Conda env create -f environment.yaml
```

## Quick Start Guide 
### Clone Repo
Create a new directory in which to clone the repo. Once created, use the terminal to enter the empty directory and run the code:
```
Git clone https://github.com/matthewfrancoeur/BINF6250_lab.git
Git checkout lab_PR
```
### Run Example Code 
An example run of the program is laid out in the route_finder.ipynb file. This example finds routes in the downtown area of Portland, Maine. To begin, download the required data running the get_graph.py file. This should download a file to the /data directory located in the root of the repo folder. Following this, sequentially run the cells in the route_finder.ipynb file. This will generate an example output using a preselected start node, a length of 3 miles, and a depth of 200,000 iterations. The “Find Routes” code chunk runs “main()” with these specifications. These and other parameters can be altered according to the details in the usage section below. 

The output of the program is a list of top routes. Routes are stored in a custom route class. The best route is plotted by default in the last cell of the route_finder.ipynb. This can be modified by altering the route_to_plot value. Furthermore, additional details about each route can be accessed using the methods of the route class (see route_class.py). For example, print (route.miles) will print the total route length in miles.

## Usage 

Modify main in the route_finder.ipynb according using the following parameters. 
```
main(graph, start node, length, iterations, buffer  = 0.1, padded = False,  store = 10)
```
+ **Graph** (MultiDiGraph): the projected and simplified graph. The loaded graph can be changed to the users needs by modifying what graph is specified in the “Open Data” section. See get_graph.py for instructions on how to download graph data from different geographic locations  

+ **Start Node** (int): the chosen start node as seen in the node visualization image. 

+ **Length** (int/float): the number of miles the route should be

+ **Iterations** (int): the number of times the algorithm searches for a route

+ **Buffer** (int/float): multiplied by the route length to get a buffer in which routes can successfully terminate without being exactly the given length (Default to 0.1, gives 10% buffer) 

+ **Padded** (bool): if True, nodes neighboring the start node are considered valid end nodes. The intent is to increases number of successful routes, particularly for long routes (Default is False)

+ **Store** (int or str: "all"): gives the number of best routes which are stored and returned to the user (Default = 10). Can also be set to “all” to store all successful routes. 

## Main Scripts and Functions

### Scripts
+ Get_graph.py: used to download test data or can be modified to download walking networks from an area of user’s choosing

+ Route_finder.ipynb: interactive notebook for generating and visualizing routes

+ Route.py: main file holding route finder code and functions

+ Route_class.py: class for storing routes

### Functions

+ main(): runs many iterations of traverse graph according to user specifications (see usage)
    + Graph_trim(): trims the input graph according to starting node and length of route. Prevents routes from exploring nodes that have limited to no chance of being part of a successful route because they are too far from the starting node. 
    + Traverse_graph(): one attempt to find a successful route
        + Choose_optimal_edge(): for edges connecting the current and next node a route is traversing, attempts to find a favorable way between them. Route finding is random, but if there is a pedestrian-exclusive way between randomly selected nodes the route should take it. 

## Limitations and Assumptions

1.	OpenStreetMaps: This data is maintained and updated by a world-wide community of users. As a result of this and the ever-changing nature of street data, errors are expected. There are actually two missing sections of path that I noticed in just my test dataset. For the purposes of this project, the data is assumed to be accurate.
2.	Nodes vs Intersections: Originally, all nodes were considered intersections. This is a good approximation, but looking at the example graph it clear that this is not always true. For example, some nodes are in the middle of streets. This is often because nodes are also used to create curves. As a result, I implemented a function that helps to remedy this problem by only counting a node in the route score if it has more than 2 connected nodes. I think there are still cases where nodes can have more than 2 connected nodes and not be an intersection, however, this is where the code ended up. This also falls short because intersecting paths are downweighed just as heavily as street intersections. While not ideal, this would only approach being a problem in the case of a dense path network, which is certainly not the norm. 
3.	Large Graphs and Long Routes: Numerous features were added to help increase the number of successful routes. These include graph trimming, which happens automatically, and parameters the user can alter like iterations, buffer, and padding. The program relies on finding a larger number of routes randomly and then returning the best, so if few routes are found the quality of returned routes suffers. Despite adding these features and testing them on the Portland dataset, they have not been benchmarked on a larger graph and with longer routes. Thus, how the program performs in these conditions remains to be seen. 
4.	Imagery Data: The satellite imagery data pulled in the notebook is from the US Geological Survey is only available for locations inside the US. Other satellite imagery options exist, but their usage rules were less clear and thus were not used for this project. 

## Evidence of Correctness
7 functions make up this tool. Four of these are tested in the test.py file using multiple cases where appropriate. Graph_trim() is not tested here because the only reasonable way to generate the expected output of the function is with the function itself, making the test circular. This function was tested visually. Main() and traverse_graph() create complex routes randomly, and as a result are similarly not tested in test.py. Instead, a validate.py file was created to show the validity of the program and the methods it uses. Running this file does 100,000 iterations of a 4 mile route starting in the center (node 142) of the Portland graph. It stores all the successful routes and quantifies the returned best route vs the average of all routes. An example output is seen below:

```
6671 successful routes found
6671 routes successful: 
     Average fraction favorable 0.7686688777945069 
     Average number of nodes: 49.73677109878579 
     Average route score: 100.0928089030963 favorable meters traveled/node 

Best route: 
     Fraction favorable 0.9639090235055621 
     Number of nodes: 31 
     Route score: 204.35973297099451 favorable meters traveled/node
```
As can be seen from the route score, the best route traversed over double the distance on favorable terrain per intersection as the average of the 6671 routes found. Additional evidence of correctness can be seen by running route_finder.ipynb as specified in the quick start guide or viewing the pre-loaded output. The notebook is set to generate routes from node 163 of the Portland graph, which sits between the downtown area of the city and a public park. The returned routes heavily favor travel through the park over the city. 

## Acknowledgments 

+ Map data copyrighted OpenStreetMap contributors and available from https://www.openstreetmap.org
+ Satellite imagery from the US Geological Survey

## References
1. Arribas-Bel, D. (2026). contextily: Context geo tiles in Python (Version 1.7.1) [Computer software]. https://contextily.readthedocs.io
2. Boeing, G. (2025). Modeling and Analyzing Urban Networks and Amenities With OSMnx. Geographical Analysis, 57(4), 567–577. https://doi.org/10.1111/gean.70009
3. Fleischmann, M., Van den Bossche, J., Jordahl, K., Richards, M. J., McBride, J., Wasserman, J., Ward, B., & Wolf, L. J. (2026). GeoPandas: Fundamental data structures for vector spatial data in Python. Computers, Environment and Urban Systems, 130, 102495. https://doi.org/10.1016/j.compenvurbsys.2026.102495
4. Gillies, S. (2026). Shapely: Manipulation and analysis of geometric objects (Version 2.2.0) [Computer software]. toblerity.org. https://github.com/Toblerity/Shapely
5. Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring Network Structure, Dynamics, and Function using NetworkX. Python in Science Conference. https://doi.org/10.25080/TCWV9851
6. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering, 9(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
7. OpenStreetMap contributors. (2017). Planet dump retrieved from https://planet.osm.org.

