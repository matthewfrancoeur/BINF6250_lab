# Portland Recreational Route Finder
## Research Question
Design a program that creates running/walking routes in Portland, Maine. These routes will be geared towards minimizing street crossings within the constraints of a given distance the user would like to go and a start/end position. The creation of such a program is important becasue it facilitates safe recreating. Additionally, I am unaware of any route planning tool that explicitly takes street crossings into consideration. 

## Algorithm 
The algorithm used in this project will be a depth first search graph traversal. The basic structure of this will be the user choosing a starting location (node) and then the algorithm will randomly traverse edges until it either reaches a suitable end node (eiter the start node or a nearby node), or the length (weights) of the edges traveresed exceed the specified distance threshold. I also plan to remove edges after a certain number of traversals (probably 2) to favor enjoyable routes that don't go on the same stretch of road continously. Successful routes, which are those that reach an end node and have a distance traversed within a threshold of what is specified by the user, will be compiled. This set will then be assessed to determine which are optimal (fewest road crossings)

## Data Plan
I plan to use the python package OSMNx, which pulls street data from OpenStreetMap. OpenStreetMap is free and publically availible. This will then be turned into a graph for analysis. 

## Success Criteria
Success for this project will look like generated routes on a map. One way to check if the program is effective is for me to chose a starting point in the city and try to design a route of a certain length that minimzes street crossing by hand, and then compare it to what my program suggests. Another test would be to use a tool like Strava (which is a popular fitness app) to suggest a route (usually based on user data) of a certain length, and then compare the number of street crossings to what my program suggests. Further, this second method could be quanitified by generating a sample of random routes of the same length from my program and strava both originating from the same random locations, and then averaging the number of road crossings across the set from each.    

## Pitfall Scan

- Street data
    - Issue: not all roads are navigable to pedestrians, raw street data will need to be edited to fit the scope of this project
    - Mitigation: I plan to start by getting the algorithm working on a simple graph built in standard python without any real street data. This will likely be dictionary based as we have done in class. After successfully doing that, I can then work on handling the real street data. For the purposes of this project, I will probably keep the scope small. This will mean creating a graph using a small but relavant area. This will likely end up being the downtown area of Portland.
- Complexity 1
    - Issue: As route lengths get longer, route posibilites increase a lot
    - Mitigation: No matter what, there will  be a drop in the percentage of successful searches by the algorithm as route length increases. Consequently, this program will probably have a sweet spot for route lengths. This will likely also depend on the road network in the area it is being used on. However, I do want to give the program the best chance of success across a wide range of possible route lengths. To do this, I hope implement measures that maximize succesful searches. One such measure would be to limit the graph before a search to only the nodes within half the route length distance from the start/end node. This prevents the search from exploring nodes it could never successfully return to an end node from given the distance parameters. Also, praticularly for longer routes, designating more than one end node would be benificial. Insead of the search having to find its way back to a single origin node within a threshold of the users specified distance to travel, it could instead make it back to one of a couple possible neighboring nodes. 
- Complexity 2
    - Issue: Wether you cross a street at a node depends on the direction you came from, the direction you leave, and the side of the street you are on.
    - Mitigation: For a while I was trying to figure out a way to do the route finding and road crossing optimization at the same time. However, with a set of unique potential routes from the depth-first search algorithm, determining the best one is a lot simpler. Some critera to judge each route by could be the number of total nodes and the longest edge traveled without a node. Also, I think it will be possible to take the series of turns a route requires ("right", "right", "left", etc.), and give a minimized number of road crossings.    

## Repo Structure
- Root
    - license
    - README.md
    - PROPOSAL.md
    - gitignore
    - environment.yml
    - scripts
        - main.py
        - create_graph.py
        - trim_graph.py
        - traverse_graph.py
        - optimal_route_finder,py
    - data
        - raw
            - street data
        - processed
            - graph data 
    
