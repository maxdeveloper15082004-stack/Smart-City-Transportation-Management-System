from data_models import City
from trie import CityAutoComplete
from searching import SearchingAlgorithms

class CityManager:
    """
    Manages cities in the transportation system.
    Uses Trie for autocomplete and various search algorithms.
    """
    
    def __init__(self):
        """Initialize the city manager"""
        self.cities = {}  # Dictionary for O(1) access by city_id
        self.city_list = []  # List for ordered storage
        self.city_autocomplete = CityAutoComplete()
        self.search_algorithms = SearchingAlgorithms()
    
    def add_city(self, city_id, name, latitude, longitude, population):
        """
        Add a new city to the system.
        
        Args:
            city_id: Unique city identifier
            name: Name of the city
            latitude: Geographic latitude
            longitude: Geographic longitude
            population: City population
            
        Returns:
            True if successful, False if city already exists
        """
        if city_id in self.cities:
            return False
        
        city = City(city_id, name, latitude, longitude, population)
        self.cities[city_id] = city
        self.city_list.append(city)
        
        # Add to autocomplete system
        self.city_autocomplete.add_city(name, city)
        
        return True
    
    def remove_city(self, city_id):
        """
        Remove a city from the system.
        
        Args:
            city_id: ID of the city to remove
            
        Returns:
            True if successful, False if city not found
        """
        if city_id not in self.cities:
            return False
        
        city = self.cities[city_id]
        
        # Remove from all data structures
        del self.cities[city_id]
        self.city_list.remove(city)
        self.city_autocomplete.remove_city(city.name)
        
        return True
    
    def search_city_by_id(self, city_id):
        """
        Search for a city by its ID.
        
        Args:
            city_id: The city ID
            
        Returns:
            City object if found, None otherwise
        """
        return self.cities.get(city_id, None)
    
    def search_city_by_name(self, name):
        """
        Search for a city by its name (exact match).
        
        Args:
            name: The city name
            
        Returns:
            City object if found, None otherwise
        """
        city = self.city_autocomplete.find_city(name)
        return city
    
    def linear_search_by_population(self, min_population):
        """
        Find all cities with population greater than or equal to min_population.
        Uses Linear Search.
        
        Args:
            min_population: Minimum population threshold
            
        Returns:
            List of cities matching criteria
        """
        results = []
        for city in self.city_list:
            if city.population >= min_population:
                results.append(city)
        return results
    
    def binary_search_by_population(self, target_population):
        """
        Binary search for cities by population.
        List must be sorted first.
        
        Args:
            target_population: Target population
            
        Returns:
            List of city indices with that population
        """
        # Sort the list by population
        sorted_cities = sorted(self.city_list, key=lambda c: c.population)
        
        # Use binary search on sorted list
        index = self.search_algorithms.binary_search(
            sorted_cities, target_population, 
            key=lambda c: c.population
        )
        
        return index
    
    def get_city_suggestions(self, prefix):
        """
        Get city name suggestions using Trie autocomplete.
        
        Args:
            prefix: The prefix to autocomplete
            
        Returns:
            List of (city_name, city_object) tuples
        """
        return self.city_autocomplete.get_suggestions(prefix)
    
    def get_all_cities(self):
        """
        Get all cities in the system.
        
        Returns:
            List of all cities
        """
        return self.city_list.copy()
    
    def get_cities_count(self):
        """
        Get the total number of cities.
        
        Returns:
            Number of cities
        """
        return len(self.cities)
    
    def display_cities(self):
        """
        Display all cities in a formatted way.
        
        Returns:
            String representation of all cities
        """
        if not self.city_list:
            return "No cities in the system."
        
        result = "\n=== ALL CITIES ===\n"
        for city in self.city_list:
            result += (f"ID: {city.city_id} | Name: {city.name} | "
                      f"Location: ({city.latitude}, {city.longitude}) | "
                      f"Population: {city.population:,}\n")
        return result
    
    def display_city_details(self, city_id):
        """
        Display detailed information about a city.
        
        Args:
            city_id: The city ID
            
        Returns:
            String representation of city details
        """
        city = self.search_city_by_id(city_id)
        if not city:
            return f"City with ID {city_id} not found."
        
        return (f"\n=== CITY DETAILS ===\n"
                f"ID: {city.city_id}\n"
                f"Name: {city.name}\n"
                f"Latitude: {city.latitude}\n"
                f"Longitude: {city.longitude}\n"
                f"Population: {city.population:,}\n"
                f"Created At: {city.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    def update_population(self, city_id, new_population):
        """
        Update city population.
        
        Args:
            city_id: The city ID
            new_population: New population value
            
        Returns:
            True if successful, False otherwise
        """
        city = self.search_city_by_id(city_id)
        if not city:
            return False
        
        city.population = new_population
        return True
    
    def get_largest_cities(self, count=5):
        """
        Get the largest cities by population.
        
        Args:
            count: Number of cities to return
            
        Returns:
            List of largest cities
        """
        sorted_cities = sorted(
            self.city_list, 
            key=lambda c: c.population, 
            reverse=True
        )
        return sorted_cities[:count]
    
    def get_smallest_cities(self, count=5):
        """
        Get the smallest cities by population.
        
        Args:
            count: Number of cities to return
            
        Returns:
            List of smallest cities
        """
        sorted_cities = sorted(self.city_list, key=lambda c: c.population)
        return sorted_cities[:count]
    
    def export_to_dict(self):
        """
        Export all cities as dictionaries.
        
        Returns:
            List of city dictionaries
        """
        return [city.to_dict() for city in self.city_list]
    
    def import_from_dict(self, cities_data):
        """
        Import cities from list of dictionaries.
        
        Args:
            cities_data: List of city dictionaries
            
        Returns:
            Number of cities imported
        """
        count = 0
        for city_data in cities_data:
            if self.add_city(
                city_data['city_id'],
                city_data['name'],
                city_data['latitude'],
                city_data['longitude'],
                city_data['population']
            ):
                count += 1
        return count
