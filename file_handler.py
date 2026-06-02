import json
import os
from datetime import datetime

class FileHandler:
    """
    Handles file I/O operations for the transportation system.
    Saves and loads system data in JSON format.
    """
    
    def __init__(self, data_dir="transportation_data"):
        """
        Initialize file handler.
        
        Args:
            data_dir: Directory to store data files
        """
        self.data_dir = data_dir
        self._create_data_directory()
    
    def _create_data_directory(self):
        """Create data directory if it doesn't exist"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def _get_file_path(self, filename):
        """
        Get full file path.
        
        Args:
            filename: The filename
            
        Returns:
            Full file path
        """
        return os.path.join(self.data_dir, filename)
    
    def save_cities(self, city_manager):
        """
        Save cities to file.
        
        Args:
            city_manager: City manager instance
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("cities.json")
            data = city_manager.export_to_dict()
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
            
            return True
        except Exception as e:
            return False
    
    def load_cities(self, city_manager):
        """
        Load cities from file.
        
        Args:
            city_manager: City manager instance
            
        Returns:
            Number of cities loaded
        """
        try:
            filepath = self._get_file_path("cities.json")
            
            if not os.path.exists(filepath):
                return 0
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            return city_manager.import_from_dict(data)
        except Exception as e:
            return 0
    
    def save_vehicles(self, vehicle_manager):
        """
        Save vehicles to file.
        
        Args:
            vehicle_manager: Vehicle manager instance
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("vehicles.json")
            data = vehicle_manager.export_to_dict()
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
            
            return True
        except Exception as e:
            return False
    
    def load_vehicles(self, vehicle_manager):
        """
        Load vehicles from file.
        
        Args:
            vehicle_manager: Vehicle manager instance
            
        Returns:
            Number of vehicles loaded
        """
        try:
            filepath = self._get_file_path("vehicles.json")
            
            if not os.path.exists(filepath):
                return 0
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            return vehicle_manager.import_from_dict(data)
        except Exception as e:
            return 0
    
    def save_passengers(self, passenger_manager):
        """
        Save passengers to file.
        
        Args:
            passenger_manager: Passenger manager instance
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("passengers.json")
            data = passenger_manager.export_to_dict()
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
            
            return True
        except Exception as e:
            return False
    
    def load_passengers(self, passenger_manager):
        """
        Load passengers from file.
        
        Args:
            passenger_manager: Passenger manager instance
            
        Returns:
            Number of passengers loaded
        """
        try:
            filepath = self._get_file_path("passengers.json")
            
            if not os.path.exists(filepath):
                return 0
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            return passenger_manager.import_from_dict(data)
        except Exception as e:
            return 0
    
    def save_trips(self, trips):
        """
        Save completed trips to file.
        
        Args:
            trips: List of trip objects
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("trips.json")
            data = [trip.to_dict() for trip in trips]
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
            
            return True
        except Exception as e:
            return False
    
    def save_routes(self, route_manager):
        """
        Save road network to file.
        
        Args:
            route_manager: Road network graph
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("routes.json")
            
            # Convert graph to serializable format
            data = {
                'vertices': list(route_manager.vertices),
                'edges': {str(k): v for k, v in route_manager.edges.items()}
            }
            
            with open(filepath, 'w') as f:
                json.dump(data, f, indent=4)
            
            return True
        except Exception as e:
            return False
    
    def load_routes(self, route_manager):
        """
        Load road network from file.
        
        Args:
            route_manager: Road network graph
            
        Returns:
            Number of routes loaded
        """
        try:
            filepath = self._get_file_path("routes.json")
            
            if not os.path.exists(filepath):
                return 0
            
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            count = 0
            for edge_str, weight in data.get('edges', {}).items():
                try:
                    # Parse the edge string
                    edge = eval(edge_str)
                    if isinstance(edge, tuple) and len(edge) == 2:
                        u, v = edge
                        route_manager.add_edge(u, v, weight)
                        count += 1
                except:
                    pass
            
            return count
        except Exception as e:
            return 0
    
    def save_all_data(self, city_manager, vehicle_manager, passenger_manager, 
                      trips, route_manager):
        """
        Save all system data to files.
        
        Args:
            city_manager: City manager instance
            vehicle_manager: Vehicle manager instance
            passenger_manager: Passenger manager instance
            trips: List of completed trips
            route_manager: Road network graph
            
        Returns:
            Dictionary with save status
        """
        results = {
            'cities': self.save_cities(city_manager),
            'vehicles': self.save_vehicles(vehicle_manager),
            'passengers': self.save_passengers(passenger_manager),
            'trips': self.save_trips(trips),
            'routes': self.save_routes(route_manager),
            'timestamp': datetime.now().isoformat()
        }
        
        return results
    
    def load_all_data(self, city_manager, vehicle_manager, passenger_manager, 
                      route_manager):
        """
        Load all system data from files.
        
        Args:
            city_manager: City manager instance
            vehicle_manager: Vehicle manager instance
            passenger_manager: Passenger manager instance
            route_manager: Road network graph
            
        Returns:
            Dictionary with load status
        """
        results = {
            'cities': self.load_cities(city_manager),
            'vehicles': self.load_vehicles(vehicle_manager),
            'passengers': self.load_passengers(passenger_manager),
            'routes': self.load_routes(route_manager),
            'timestamp': datetime.now().isoformat()
        }
        
        return results
    
    def export_analytics_report(self, analytics):
        """
        Export analytics report to file.
        
        Args:
            analytics: Analytics instance
            
        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self._get_file_path("analytics_report.txt")
            report = analytics.generate_full_report()
            
            with open(filepath, 'w') as f:
                f.write(report)
            
            return True
        except Exception as e:
            return False
    
    def get_data_directory_info(self):
        """
        Get information about saved data files.
        
        Returns:
            Dictionary with file information
        """
        info = {
            'directory': self.data_dir,
            'exists': os.path.exists(self.data_dir),
            'files': {}
        }
        
        if info['exists']:
            for filename in os.listdir(self.data_dir):
                filepath = self._get_file_path(filename)
                if os.path.isfile(filepath):
                    size = os.path.getsize(filepath)
                    info['files'][filename] = {
                        'size': size,
                        'size_mb': round(size / (1024 * 1024), 2)
                    }
        
        return info
    
    def clear_all_data(self):
        """
        Clear all saved data files.
        
        Returns:
            Number of files deleted
        """
        count = 0
        try:
            if os.path.exists(self.data_dir):
                for filename in os.listdir(self.data_dir):
                    filepath = self._get_file_path(filename)
                    if os.path.isfile(filepath):
                        os.remove(filepath)
                        count += 1
        except Exception as e:
            pass
        
        return count
