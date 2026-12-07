"""Directed graph representation and connected-component algorithms.

Provides weakly and strongly connected component calculations using DFS-based
traversal. The implementation uses outgoing and incoming adjacency sets.
"""


class Graph:
    def __init__(self, vertices=set()):
        self._vertices = set(vertices)
        self._edges_outgoing = dict()
        self._edges_incoming = dict()

    def add_edge(self, v1, v2):
        self._vertices.add(v1)
        self._vertices.add(v2)

        try:
            self._edges_outgoing[v1].add(v2)
        except KeyError:
            self._edges_outgoing[v1] = {v2}
        try:
            self._edges_incoming[v2].add(v1)
        except KeyError:
            self._edges_incoming[v2] = {v1}

    def add_edges(self, edges):
        for edge in edges:
            self.add_edge(edge[0], edge[1])

    @property
    def vertices_count(self):
        return len(self._vertices)

    @property
    def edges_count(self):
        return sum(len(vs) for vs in self._edges_outgoing.values())

    def tails(self, vertex):
        """Get a set of all tails of incoming edges, i.e.
        all v's such that v-->vertex."""
        return self._edges_incoming.get(vertex, {})

    def heads(self, vertex):
        """Get a set of all heads of outgoing edges, i.e.
        all v's such that vertex-->v."""
        return self._edges_outgoing.get(vertex, {})

    def adj(self, vertex):
        return self.heads(vertex)

    @property
    def vertices(self):
        return self._vertices

    # @property
    # def edges(self):
    #    return self._edges

    def __str__(self):
        return "Graph with %d vertices and %d edges" % (
            self.vertices_count,
            self.edges_count,
        )

    def subcomponent(self, vertices):
        component = Graph(vertices)
        component._edges_outgoing = {
            v: (self._edges_outgoing[v] & vertices)
            for v in vertices
            if v in self._edges_outgoing
        }
        component._edges_incoming = {
            v: (self._edges_incoming[v] & vertices)
            for v in vertices
            if v in self._edges_incoming
        }
        return component

    def lwcc(self):
        # Define the DFS routine
        def dfs(start_vertex):
            stack = [start_vertex]
            visited = set()
            while stack:
                v = stack.pop()
                if v not in visited:
                    visited.add(v)
                    for w in self.heads(v):
                        stack.append(w)
                    for w in self.tails(v):
                        stack.append(w)
            return visited

        # We want to visit every vertex at least once
        remaining_vertices = self._vertices.copy()

        # While iterating, we will keep only the largest component
        largest_component = Graph()  # Empty dummy graph of size 0

        while remaining_vertices:  # As long as any vertex is unvisited
            # DFS starting on any random unvisited vertex
            connected_vertices = dfs(remaining_vertices.pop())

            # Remove the visited vertices from the set of remaining vertices
            remaining_vertices -= connected_vertices

            # Create a sub-component of this graph from the connected vertices
            component = self.subcomponent(connected_vertices)

            # Keep only the largest weakily connected component found so far
            if component.vertices_count > largest_component.vertices_count:
                largest_component = component

            # TODO: break off if no larger component can be found anymore

        return largest_component

    def _scc(self):
        """Based on an algorithm by Gabow (2000) and inspired by
        http://code.activestate.com/recipes/578507-strongly-connected-components-of-a-directed-graph/"""

        stack, boundaries = [], []
        index = {}
        identified = set()

        # Define the DFS routine
        def dfs(start_vertex):
            index[start_vertex] = len(stack)
            stack.append(start_vertex)
            boundaries.append(index[start_vertex])

            for w in self.heads(start_vertex):
                if w not in index:
                    yield from dfs(w)
                elif w not in identified:
                    while index[w] < boundaries[-1]:
                        boundaries.pop()

            if index[start_vertex] == boundaries[-1]:
                boundaries.pop()
                scc = set(stack[index[start_vertex] :])
                del stack[index[start_vertex] :]
                identified.update(scc)
                yield scc

        for v in self.vertices:
            if v not in index:
                yield from dfs(v)

    def lscc(self):
        # While iterating, we will keep only the largest component
        largest_component = Graph()  # Empty dummy graph of size 0

        for c in self._scc():
            # Create a sub-component of this graph from the connected vertices
            component = self.subcomponent(c)

            # Keep only the largest strongly connected component found so far
            if component.vertices_count > largest_component.vertices_count:
                largest_component = component

            # TODO: break off if no larger component can be found anymore

        return largest_component
