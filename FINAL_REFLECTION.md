## What Went Right
I think the biggest success of this project was its relative simplicity. Several factors contribute to this simplicity, the biggest of which being the actual code of the DFS algorithm. This code is moslty just random graph traversal and couple helper function. Not having to overextend myself on code allowed me to clearly comment, test, and visualize the results. This gives the project a professional feel which I am proud of. Additionally, I was able to curate a tight list of packages that did a lot of the heavy lifting for me in all aspects of this project. OSMnx (Boeing, 2025) simplified data collection and graph creation, NetworkX (Hagberg et al., 2008) allowed for simple graph traversal, and contextily, GeoPandas and matplotlib (Arribas-Bel, 2026; Fleischmann et al., 2026; Hunter, 2007) turned the basic graphs into professional outputs.  

Another success of this project is that I think it’s close to something that could be useful to other people. The only other route finder I have experience using is the one available through Strava, which is a popular exercise tracking app. While I don’t think mine is better, Strava locks this feature behind a paid subscription, and because of this I do think my program has a real use case. I wouldn’t be surprised if I use it in the future.  


## What went Wrong/What was Hard

Originally, I wanted the program to create routes that minimized the number of streets crossed. I quickly realized that this was going to be very challenging because it involved quantifying a lot of relative data. For example, the number of street crossings a route takes requires knowing what street and what side of the street a person is on, what direction they are going, what street they are turning on, and how they turned (did they also cross to the other side of the street?). figuring this all out seemed like a nightmare, so I instead got at the same idea of creating enjoyable routes for recreating using the objective metrics contained in the data. These metrics where road type and nodes (intersections), which were used to assign score to routes. I also originally wanted to do a graph traversal that was weighted rather than completely random. This isn’t a terrible idea, but at the time I was overcomplicating the project when I should have been just trying to start with the basics of getting and traversing a graph. 


This leads into the most challenging aspect of the project, which was working with street data. Even with the relatively small graph I used to create and validate my program, I still struggled to completely grasp why everything in the graph was the way it was. Part of this goes back to the limitation of OpenStreetMap (OpenStreetMap contributors, 2017) but I think it also it partially the result of my limited understanding of how OSMnx (Boeing, 2025) creates its output graph. In addition to creating the data, accessing it came with challenges. I originally indented to make use of GeoPandas (Fleischmann et al., 2026) data frames storing the nodes and edges of the graph and then query them for graph traversal. After consulting with Claude (Anthropic, 2026), I ended up using some built in functions of the NetworkX graph (Hagberg et al., 2008) itself to simplify this process. Similarly, I found Claude useful for visualizing the data and routes. While I have an okay understanding of how these plots are generated, Claude (Anthropic, 2026),  was certainly a crutch in this area. In sum, I found the DFS algorithm to be relatively straightforward, while creating the algorithm-data interface and user visualizations was challenging.  

## Algorithmic Lessons

The DFS algorithm fit the problem well. In the context of recreational route planning, I think the randomness ends up being a benefit by facilitating the creation of interesting routes. One limitation of this randomness, however, came when the program was set to large number of iterations. In this case the algorithm could find best routes that repeated the same sections of high-scoring paths/roads according to the algorithm’s criteria. My algorithm currently doesn’t allow backtracking unless they are necessary, however, limitations on the number of times the same edges can be traveled would be a good way to address this problem. The number of iterations where this problem arises is also likely dependent of the graph size and route length the user is looking for. 

A more efficient algorithm for the same use might also involve a DFS, but with weighted edges, as previously mentioned. Such an algorithm would be more likely to traverse an edge favorable to pedestrians. While beneficial for finding routes efficiently, this would come with added code complexity. Additionally, it would come with meaningful results tradeoffs. For example, the algorithm may rarely find/explore a large pedestrian friendly area that is “hidden” behind a series downweighed edges if a closer upweighted edge leads a different way. This relates to the idea of finding local vs global maxima that we have discussed in class. Nevertheless, this would be an interesting direction to explore.

## Future Directions

The most immediate future direction for this project is to convert the output into a more usable format. As it currently stands, routes are visualized on a satellite map. This is good for proof of concept and could be used by someone to get a general idea of where they should go but does not actually serve as an effective navigational tool. This problem becomes especially evident when the route overlaps itself. To fix this, I hope to create a script to convert the routes into GPX files that can be interpreted by navigational apps and watches. I think I have all the necessary data and just need to do some rearranging. 

Another future direction would be creating better graphs. This would likely involve fine-tuning package settings, but it could also mean creating a dedicated graph processing pipeline to create a more accurate starting point for routes. 

## References and AI Usage

### AI Usage 
**Description**: Claude (Sonnet 5.5) was used in the completion of this project. 

**Uses**: Implementing and understanding the following. 
* satellite imagery with contextily
* node annotation coloring, route plotting, and general plotting with matplotlib
* pytest function test code (focus on the structure of a test)
* graph trimming using shapely circle geometry
* the \_\_lt\_\_ and \_\_str\_\_ class methods for route sorting and printing
* also discussed how to get routes into files for navigation apps and watches (not implemented)

**Justification**: Helped streamline a number of processes that were not central focuses of my project, but greatly added to the overall result. For example, adding satellite imagery instead of having a black background. Also, it helped improve my understand of a number of important coding concepts like function testing and the \_\_lt\_\_ and \_\_str\_\_ methods. 

### References
1. Anthropic. (2026). *Claude Sonnet 5.5* [Large Language Model]. https://claude.com/ 
2. Arribas-Bel, D. (2026). contextily: Context geo tiles in Python (Version 1.7.1) [Computer software]. https://contextily.readthedocs.io
3. Boeing, G. (2025). Modeling and Analyzing Urban Networks and Amenities With OSMnx. Geographical Analysis, 57(4), 567–577. https://doi.org/10.1111/gean.70009
4. Fleischmann, M., Van den Bossche, J., Jordahl, K., Richards, M. J., McBride, J., Wasserman, J., Ward, B., & Wolf, L. J. (2026). GeoPandas: Fundamental data structures for vector spatial data in Python. Computers, Environment and Urban Systems, 130, 102495. https://doi.org/10.1016/j.compenvurbsys.2026.102495
5. Gillies, S. (2026). Shapely: Manipulation and analysis of geometric objects (Version 2.2.0) [Computer software]. toblerity.org. https://github.com/Toblerity/Shapely
6. Hagberg, A. A., Schult, D. A., & Swart, P. J. (2008). Exploring Network Structure, Dynamics, and Function using NetworkX. Python in Science Conference. https://doi.org/10.25080/TCWV9851
7. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. Computing in Science & Engineering, 9(3), 90–95. https://doi.org/10.1109/MCSE.2007.55
8. OpenStreetMap contributors. (2017). Planet dump retrieved from https://planet.osm.org.

