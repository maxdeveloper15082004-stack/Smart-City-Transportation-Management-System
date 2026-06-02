from collections import deque, defaultdict

class Graph:
    """
    Graph implementation using adjacency list.
    Represents the road network between cities.
    """
    
    def __init__(self, is_directed=False):
        """
        Initialize an empty graph.
        
        Args:
            is_directed: True for directed graph, False for undirected
        """
        self.adjacency_list = defaultdict(list)
        self.is_directed = is_directed
        self.vertices = set()
        self.edges = {}  # Store edge weights
    
    def add_vertex(self, vertex):
        """
        Add a vertex to the graph.
        
        Args:
            vertex: The vertex to add
        """
        self.vertices.add(vertex)
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []
    
    def add_edge(self, u, v, weight=1):
        """
        Add an edge between two vertices.
        
        Args:
            u: Source vertex
            v: Destination vertex
            weight: Weight of the edge (default 1)
        """
        self.add_vertex(u)
        self.add_vertex(v)
        
        if v not in self.adjacency_list[u]:
            self.adjacency_list[u].append(v)
        
        if not self.is_directed and u not in self.adjacency_list[v]:
            self.adjacency_list[v].append(u)
        
        # Store edge weight
        self.edges[(u, v)] = weight
        if not self.is_directed:
            self.edges[(v, u)] = weight
    
    def remove_edge(self, u, v):
        """
        Remove an edge between two vertices.
        
        Args:
            u: Source vertex
            v: Destination vertex
        """
        if v in self.adjacency_list[u]:
            self.adjacency_list[u].remove(v)
        
        if not self.is_directed and u in self.adjacency_list[v]:
            self.adjacency_list[v].remove(u)
        
        if (u, v) in self.edges:
            del self.edges[(u, v)]
        if (v, u) in self.edges:
            del self.edges[(v, u)]
    
    def remove_vertex(self, vertex):
        """
        Remove a vertex and all its edges.
        
        Args:
            vertex: The vertex to remove
        """
        if vertex in self.vertices:
            self.vertices.remove(vertex)
        
        # Remove all edges connected to this vertex
        for u in list(self.adjacency_list.keys()):
            if vertex in self.adjacency_list[u]:
                self.adjacency_list[u].remove(vertex)
        
        # Remove the vertex's adjacency list
        if vertex in self.adjacency_list:
            del self.adjacency_list[vertex]
    
    def get_neighbors(self, vertex):
        """
        Get all neighbors of a vertex.
        
        Args:
            vertex: The vertex
            
        Returns:
            List of neighboring vertices
        """
        return self.adjacency_list.get(vertex, [])
    
    def bfs(self, start_vertex):
        """
        Breadth-First Search (BFS).
        
        Args:
            start_vertex: The starting vertex
            
        Returns:
            List of vertices in BFS order
        """
        visited = set()
        queue = deque([start_vertex])
        visited.add(start_vertex)
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return result
    
    def dfs(self, start_vertex):
        """
        Depth-First Search (DFS).
        
        Args:
            start_vertex: The starting vertex
            
        Returns:
            List of vertices in DFS order
        """
        visited = set()
        result = []
        self._dfs_recursive(start_vertex, visited, result)
        return result
    
    def _dfs_recursive(self, vertex, visited, result):
        """
        Helper method for recursive DFS.
        
        Args:
            vertex: The current vertex
            visited: Set of visited vertices
            result: List to store traversal order
        """
        visited.add(vertex)
        result.append(vertex)
        
        for neighbor in self.adjacency_list[vertex]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)
    
    def display(self):
        """
        Display the graph as an adjacency list.
        
        Returns:
            Dictionary representation of the graph
        """
        return dict(self.adjacency_list)
    
    def get_vertex_count(self):
        """
        Get the number of vertices in the graph.
        
        Returns:
            Number of vertices
        """
        return len(self.vertices)
    
    def get_edge_count(self):
        """
        Get the number of edges in the graph.
        
        Returns:
            Number of edges
        """
        return len(self.edges)


class RoadNetwork(Graph):
    """
    Graph subclass representing the city road network.
    Cities are vertices, roads are edges with distances as weights.
    """
    
    def __init__(self):
        """Initialize road network (undirected graph)"""
        super().__init__(is_directed=False)
    
    def connect_cities(self, city1, city2, distance):
        """
        Connect two cities with a road.
        
        Args:
            city1: First city
            city2: Second city
            distance: Distance between cities
        """
        self.add_edge(city1, city2, distance)
    
    def disconnect_cities(self, city1, city2):
        """
        Remove the road between two cities.
        
        Args:
            city1: First city
            city2: Second city
        """
        self.remove_edge(city1, city2)
    
    def get_connected_cities(self, city):
        """
        Get all cities directly connected to a given city.
        
        Args:
            city: The city
            
        Returns:
            List of connected cities
        """
        return self.get_neighbors(city)
    
    def get_distance(self, city1, city2):
        """
        Get the distance between two connected cities.
        
        Args:
            city1: First city
            city2: Second city
            
        Returns:
            Distance or None if not connected
        """
        return self.edges.get((city1, city2), None)
    
    def explore_network_bfs(self, start_city):
        """
        Explore the network using BFS.
        
        Args:
            start_city: Starting city
            
        Returns:
            List of cities in BFS order
        """
        return self.bfs(start_city)
    
    def explore_network_dfs(self, start_city):
        """
        Explore the network using DFS.
        
        Args:
            start_city: Starting city
            
        Returns:
            List of cities in DFS order
        """
        return self.dfs(start_city)
