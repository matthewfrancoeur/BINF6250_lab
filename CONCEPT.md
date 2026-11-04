## Project Recap
Design a program that creates running/walking routes in Portland, Maine. These routes will be geared towards minimizing street crossings within the constraints of a given distance the user would like to go and a start/end position. The creation of such a program is important becasue it facilitates safe recreating. This will primarily involve a depth-first search graph traversal algorithm to create a list of potential routes. This list will then be assessed to determine which is optimal in terms of road crossings. This project will be developed on graphs implemented in base python, but will then expand to use publically availible street data pulled from OpenStreetMap by the python package OSMNx. 

## Inputs, Outputs, and Assumptions
- Key Assumptions: 
    - First prototype will be made on ideal graph created without real street data. This graph will be a grid that is "oriented" so up is north, right is east, down is south, and left is west. 
- Inputs: A user defined start/end node (int) and a route length in arbitrarty units (int). The algorithm will also need a graph as input. This will be created ahead of time as a dictionary. Node numbers will be keys and values will be a list of tuples. The tuples will contain connected nodes, the distance from the key node to the connected node, and the direction of the connection. North will be "N", south with be "S", east will eb "E" and west will be "W".
- Outputs: A route sting. This will contain a starting direction (north, south, east, or west), 
and a directon to go at every encountered node. It will also contain the todal distance traveled, what side of the street to start on, and when to cross to the other. For a simple example of going around a single block starting on its bottom left node "Directions: NESW, Distance: 1.5, Crosses: none"  

ex graph of a graph for two connected points
    graph = {1: [(2,6,"N")], 2: [(1,6,"S")]}

## Detailed Pseudocode

traverse_graph(start, length, graph)
    define start position (start)
    define start distance traveled (0)
    define end condition (range(length) +- some threshold)
    define return list of directions
    while node != start and distance traveled not in end condtion and iterations < cutoff
        next node is random random node chosen from current nodes connceted nodes
        distance traveled is distance traveled + length of this connection
        append direction to return list of directions
        iterations = iterations + 1
    if node == start and distance traveled in end condtion 
        return(list of directions, distance traveled)
    else
        return(None)

minimize_crossings(list of directions):
    convert list of directions to list or relative directions (straight, right, left)
    run length encode it by direction taken, removing straights ("3R2L2R")
    set starting side of street to first direction ("R")
    create switch sides list
    iterate through string:
        starting at the second number, which is the first direction change:
        if this number is > 1 it is benificial to continue on the opposite side of the street
        if this number == 1, it is the same
        record switches in switch sides list
    return(switch sides list)

    some logic:
        - if you are on the right side of the street and want to stay there, a left turn involves 2 street crossings. If your next turn is right, this adds 0 additional crossins. Total is 2 
        - on the other hand, if you continue on the left side of the street you only have to cross 1. If your next turn is also left, you have to cross 0 streets to make this turn. 

    

## Complexity and Bottlenecks
## Validation and Testing Plan
## Updated Pitfall and Risk Log
- All pitfalls still seem relavant to this project