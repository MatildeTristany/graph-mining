import networkx as nx


class Graph(nx.DiGraph):
    def __init(data=None, nodes=set(), **attr):
        super().__init__(self, data, **attr)
        self.add_nodes_from(nodes)
    
    def __str__(self):
        return ('Graph with %d vertices and %d edges'
                % (self.number_of_nodes(), self.number_of_edges()))
    
    def subgraph(self, nodes):
        return Graph(super().subgraph(nodes))

    def lwcc(self):
        
        # While iterating, we will keep only the largest component
        largest_component = []  # empty dummy component of size 0
        
        for component in nx.weakly_connected_components(self):
            # keep only the largest found component
            if len(component) > len(largest_component):
                largest_component = component
            
            # TODO: break off if no larger component can be found anymore
        
        return self.subgraph(largest_component)

    def lscc(self):
        # While iterating, we will keep only the largest component
        largest_component = []  # empty dummy component of size 0
        
        for component in nx.strongly_connected_components(self):
            # keep only the largest found component
            if len(component) > len(largest_component):
                largest_component = component
            
            # TODO: break off if no larger component can be found anymore
        
        return self.subgraph(largest_component)
