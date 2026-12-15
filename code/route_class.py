class Route:
    """Class for routes

    Attributes:
        route (list[tuples]): list of tuples[int, int, int] defining edges of a route
        total_meters (float): total meters of route
        total_miles (float): total miles of route
        terrain (dict): has keys "good" and "bad" which store the fraction of total meters of preferable and non-preferable terrain respectively
        num_nodes (int): number of nodes the route traverses, only intersection nodes are counted (nodes connected to > 2 other nodes)
        score (float): favorability score for comparison to other routes found
        fraction_favorable (float): fraction of total route length that is on favorable terrain

    """
    def __init__(self, route: list[tuple], total_meters: float, terrain: dict, nodes: int):
        """Initialize the object.
        
        Args:
            route (list[tuples]): list of tuples[int, int, int] defining edges of a route
            total_meters (float): total meters of route
            terrain (dict): has keys "good" and "bad" which store the fraction of total meters of preferable and non-preferable terrain respectively
            num_nodes (int): number of nodes route traverses

        """
        self.route = route
        self.meters = total_meters
        self.miles = self.meters/1609.344
        self.terrain = terrain
        self.num_nodes = nodes
        self.score = self.terrain["good"]/self.num_nodes
        self.fraction_favorable = self.terrain["good"]/(self.terrain["good"] + self.terrain["bad"])

    def __str__(self):
        """Define print
        """
        return(f"route of length {self.miles} miles")

    def __lt__(self, other):
        """Define of routes by score
        """
        return(self.score < other.score)
