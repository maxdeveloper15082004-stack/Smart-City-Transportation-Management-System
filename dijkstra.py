from collections import defaultdict
import heapq

class Dijkstra:
    """
    Dijkstra's Shortest Path Algorithm implementation.
    Finds the shortest path between two vertices in a weighted graph.
    """
    
    def __init__(self, graph_adjacency_list, edges):
        """
        Initialize Dijkstra's algorithm with graph data.
        
        Args:
            graph_adjacency_list: Dictionary representing adjacency list
            edges: Dictionary containing edge weights
        """
        self.graph = graph_adjacency_list
        self.edges = edges
    
    def find_shortest_path(self, start, end):
        """
        Find the shortest path from start to end vertex.
        
        Args:
            start: Starting vertex
            end: Ending vertex
            
        Returns:
            Tuple of (shortest_distance, path)
        """
        # Initialize distances and visited set
        distances = {vertex: float('inf') for vertex in self.graph}
        distances[start] = 0
        previous = {vertex: None for vertex in self.graph}
        visited = set()
        
        # Min heap: (distance, vertex)
        priority_queue = [(0, start)]
        
        while priority_queue:
            current_distance, current_vertex = heapq.heappop(priority_queue)
            
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            # If we reached the destination, we can stop
            if current_vertex == end:
                break
            
            # Check neighbors
            for neighbor in self.graph.get(current_vertex, []):
                if neighbor in visited:
                    continue
                
                # Get edge weight
                edge_weight = self.edges.get((current_vertex, neighbor), 1)
                new_distance = distances[current_vertex] + edge_weight
                
                # If we found a shorter path, update it
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_vertex
                    heapq.heappush(priority_queue, (new_distance, neighbor))
        
        # Reconstruct path
        path = []
        current = end
        
        if distances[end] == float('inf'):
            return float('inf'), []  # No path found
        
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        
        return distances[end], path
    
    def find_shortest_paths_from(self, start):
        """
        Find shortest paths from start to all other vertices.
        
        Args:
            start: Starting vertex
            
        Returns:
            Dictionary with distances to all vertices
        """
        distances = {vertex: float('inf') for vertex in self.graph}
        distances[start] = 0
        previous = {vertex: None for vertex in self.graph}
        visited = set()
        
        priority_queue = [(0, start)]
        
        while priority_queue:
            current_distance, current_vertex = heapq.heappop(priority_queue)
            
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            for neighbor in self.graph.get(current_vertex, []):
                if neighbor in visited:
                    continue
                
                edge_weight = self.edges.get((current_vertex, neighbor), 1)
                new_distance = distances[current_vertex] + edge_weight
                
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous[neighbor] = current_vertex
                    heapq.heappush(priority_queue, (new_distance, neighbor))
        
        return distances
    
    def get_path_details(self, start, end):
        """
        Get detailed path information.
        
        Args:
            start: Starting vertex
            end: Ending vertex
            
        Returns:
            Dictionary with path details
        """
        distance, path = self.find_shortest_path(start, end)
        
        if not path:
            return {
                'found': False,
                'start': start,
                'end': end,
                'distance': float('inf'),
                'path': []
            }
        
        # Calculate detailed route information
        route_details = []
        total_distance = 0
        
        for i in range(len(path) - 1):
            current = path[i]
            next_vertex = path[i + 1]
            edge_distance = self.edges.get((current, next_vertex), 0)
            total_distance += edge_distance
            
            route_details.append({
                'from': current,
                'to': next_vertex,
                'distance': edge_distance,
                'cumulative_distance': total_distance
            })
        
        return {
            'found': True,
            'start': start,
            'end': end,
            'distance': distance,
            'path': path,
            'route_details': route_details
        }
    
    def find_all_shortest_paths(self, start, end):
        """
        Find all shortest paths (in case of ties) from start to end.
        
        Args:
            start: Starting vertex
            end: Ending vertex
            
        Returns:
            List of all shortest paths
        """
        shortest_distance, main_path = self.find_shortest_path(start, end)
        
        if shortest_distance == float('inf'):
            return []
        
        all_paths = []
        
        def dfs(current, target, visited, path, current_distance):
            """DFS to find all paths with the shortest distance"""
            if current == target:
                if current_distance == shortest_distance:
                    all_paths.append(path[:])
                return
            
            visited.add(current)
            
            for neighbor in self.graph.get(current, []):
                if neighbor not in visited:
                    edge_weight = self.edges.get((current, neighbor), 1)
                    new_distance = current_distance + edge_weight
                    
                    if new_distance <= shortest_distance:
                        path.append(neighbor)
                        dfs(neighbor, target, visited, path, new_distance)
                        path.pop()
            
            visited.remove(current)
        
        dfs(start, end, set(), [start], 0)
        
        return all_paths


class RouteOptimizer:
    """
    Route optimizer using Dijkstra's algorithm.
    Provides route planning for transportation system.
    """
    
    def __init__(self, road_network):
        """
        Initialize route optimizer.
        
        Args:
            road_network: Graph object representing the road network
        """
        self.dijkstra = Dijkstra(
            road_network.adjacency_list,
            road_network.edges
        )
    
    def get_shortest_route(self, source_city, destination_city):
        """
        Get the shortest route between two cities.
        
        Args:
            source_city: Starting city
            destination_city: Destination city
            
        Returns:
            Route details
        """
        return self.dijkstra.get_path_details(source_city, destination_city)
    
    def estimate_travel_time(self, distance, avg_speed=50):
        """
        Estimate travel time based on distance and speed.
        
        Args:
            distance: Distance in km
            avg_speed: Average speed in km/h (default 50)
            
        Returns:
            Estimated time in hours
        """
        if distance == float('inf'):
            return float('inf')
        return distance / avg_speed
    
    def get_route_with_time(self, source_city, destination_city, avg_speed=50):
        """
        Get route with estimated travel time.
        
        Args:
            source_city: Starting city
            destination_city: Destination city
            avg_speed: Average speed in km/h
            
        Returns:
            Route details with travel time
        """
        route = self.get_shortest_route(source_city, destination_city)
        
        if route['found']:
            route['travel_time_hours'] = self.estimate_travel_time(
                route['distance'], avg_speed
            )
            route['travel_time_minutes'] = route['travel_time_hours'] * 60
        else:
            route['travel_time_hours'] = float('inf')
            route['travel_time_minutes'] = float('inf')
        
        return route
