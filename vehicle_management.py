from data_models import Vehicle
from bst import VehicleRecordBST
from sorting import SortingAlgorithms
from searching import SearchingAlgorithms

class VehicleManager:
    """
    Manages vehicles in the transportation system.
    Uses BST for efficient vehicle lookup and various algorithms for analysis.
    """
    
    def __init__(self):
        """Initialize the vehicle manager"""
        self.vehicles = {}  # Dictionary for quick access
        self.vehicle_list = []  # List for iteration
        self.vehicle_bst = VehicleRecordBST()  # BST for indexed search
        self.sorting_algorithms = SortingAlgorithms()
        self.search_algorithms = SearchingAlgorithms()
    
    def add_vehicle(self, vehicle_id, vehicle_type, license_plate, capacity, city_id):
        """
        Add a new vehicle to the system.
        
        Args:
            vehicle_id: Unique vehicle identifier
            vehicle_type: Type of vehicle (car, bus, taxi)
            license_plate: License plate number
            capacity: Seating capacity
            city_id: Current city location
            
        Returns:
            True if successful, False if vehicle already exists
        """
        if vehicle_id in self.vehicles:
            return False
        
        vehicle = Vehicle(vehicle_id, vehicle_type, license_plate, capacity, city_id)
        self.vehicles[vehicle_id] = vehicle
        self.vehicle_list.append(vehicle)
        self.vehicle_bst.add_vehicle(vehicle_id, vehicle)
        
        return True
    
    def remove_vehicle(self, vehicle_id):
        """
        Remove a vehicle from the system.
        
        Args:
            vehicle_id: ID of the vehicle to remove
            
        Returns:
            True if successful, False if vehicle not found
        """
        if vehicle_id not in self.vehicles:
            return False
        
        vehicle = self.vehicles[vehicle_id]
        del self.vehicles[vehicle_id]
        self.vehicle_list.remove(vehicle)
        self.vehicle_bst.remove_vehicle(vehicle_id)
        
        return True
    
    def search_vehicle_by_id(self, vehicle_id):
        """
        Search for a vehicle by its ID (O(1) using BST).
        
        Args:
            vehicle_id: The vehicle ID
            
        Returns:
            Vehicle object if found, None otherwise
        """
        return self.vehicle_bst.find_vehicle(vehicle_id)
    
    def search_vehicle_by_license_plate(self, license_plate):
        """
        Search for a vehicle by license plate using linear search.
        
        Args:
            license_plate: The license plate
            
        Returns:
            Vehicle object if found, None otherwise
        """
        index = self.search_algorithms.linear_search(
            self.vehicle_list, license_plate,
            key=lambda v: v.license_plate
        )
        
        if index != -1:
            return self.vehicle_list[index]
        return None
    
    def search_vehicles_by_type(self, vehicle_type):
        """
        Get all vehicles of a specific type.
        
        Args:
            vehicle_type: Type of vehicle to search
            
        Returns:
            List of vehicles of that type
        """
        return [v for v in self.vehicle_list if v.vehicle_type == vehicle_type]
    
    def search_vehicles_by_status(self, status):
        """
        Get all vehicles with a specific status.
        
        Args:
            status: Vehicle status
            
        Returns:
            List of vehicles with that status
        """
        return [v for v in self.vehicle_list if v.status == status]
    
    def search_vehicles_by_city(self, city_id):
        """
        Get all vehicles currently in a specific city.
        
        Args:
            city_id: City ID
            
        Returns:
            List of vehicles in that city
        """
        return [v for v in self.vehicle_list if v.current_location == city_id]
    
    def get_available_vehicles(self):
        """
        Get all available vehicles.
        
        Returns:
            List of available vehicles
        """
        return self.search_vehicles_by_status('available')
    
    def get_available_vehicles_in_city(self, city_id):
        """
        Get all available vehicles in a specific city.
        
        Args:
            city_id: City ID
            
        Returns:
            List of available vehicles in that city
        """
        return [v for v in self.vehicle_list 
                if v.status == 'available' and v.current_location == city_id]
    
    def get_all_vehicles(self):
        """
        Get all vehicles in the system.
        
        Returns:
            List of all vehicles
        """
        return self.vehicle_list.copy()
    
    def get_vehicle_count(self):
        """
        Get the total number of vehicles.
        
        Returns:
            Number of vehicles
        """
        return len(self.vehicles)
    
    def sort_by_rating(self, reverse=True):
        """
        Sort vehicles by rating (using Merge Sort).
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of vehicles sorted by rating
        """
        return self.sorting_algorithms.merge_sort(
            self.vehicle_list,
            key=lambda v: v.rating,
            reverse=reverse
        )
    
    def sort_by_distance(self, reverse=True):
        """
        Sort vehicles by total distance traveled (using Quick Sort).
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of vehicles sorted by distance
        """
        return self.sorting_algorithms.quick_sort(
            self.vehicle_list,
            key=lambda v: v.total_distance,
            reverse=reverse
        )
    
    def sort_by_trips(self, reverse=True):
        """
        Sort vehicles by number of trips.
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of vehicles sorted by trips
        """
        return self.sorting_algorithms.heap_sort(
            self.vehicle_list,
            key=lambda v: v.total_trips,
            reverse=reverse
        )
    
    def get_best_vehicles(self, count=10):
        """
        Get the top-rated vehicles.
        
        Args:
            count: Number of vehicles to return
            
        Returns:
            List of best-rated vehicles
        """
        sorted_vehicles = self.sort_by_rating(reverse=True)
        return sorted_vehicles[:count]
    
    def get_most_active_vehicles(self, count=10):
        """
        Get the most active vehicles (by trips).
        
        Args:
            count: Number of vehicles to return
            
        Returns:
            List of most active vehicles
        """
        sorted_vehicles = self.sort_by_trips(reverse=True)
        return sorted_vehicles[:count]
    
    def update_vehicle_status(self, vehicle_id, new_status):
        """
        Update a vehicle's status.
        
        Args:
            vehicle_id: The vehicle ID
            new_status: New status
            
        Returns:
            True if successful, False otherwise
        """
        vehicle = self.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        return vehicle.update_status(new_status)
    
    def update_vehicle_location(self, vehicle_id, city_id):
        """
        Update a vehicle's current location.
        
        Args:
            vehicle_id: The vehicle ID
            city_id: New city location
            
        Returns:
            True if successful, False otherwise
        """
        vehicle = self.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        vehicle.update_location(city_id)
        return True
    
    def complete_trip(self, vehicle_id, distance, rating):
        """
        Record a completed trip for a vehicle.
        
        Args:
            vehicle_id: The vehicle ID
            distance: Distance traveled
            rating: Trip rating
            
        Returns:
            True if successful, False otherwise
        """
        vehicle = self.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        vehicle.add_distance(distance)
        vehicle.complete_trip(rating)
        return True
    
    def refuel_vehicle(self, vehicle_id):
        """
        Refuel a vehicle.
        
        Args:
            vehicle_id: The vehicle ID
            
        Returns:
            True if successful, False otherwise
        """
        vehicle = self.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return False
        
        vehicle.refuel()
        return True
    
    def get_vehicles_needing_fuel(self, fuel_threshold=20.0):
        """
        Get vehicles that need refueling.
        
        Args:
            fuel_threshold: Fuel level threshold
            
        Returns:
            List of vehicles needing fuel
        """
        return [v for v in self.vehicle_list if v.fuel_level < fuel_threshold]
    
    def display_vehicles(self):
        """
        Display all vehicles in a formatted way.
        
        Returns:
            String representation of all vehicles
        """
        if not self.vehicle_list:
            return "No vehicles in the system."
        
        result = "\n=== ALL VEHICLES ===\n"
        for vehicle in self.vehicle_list:
            result += (f"ID: {vehicle.vehicle_id} | Type: {vehicle.vehicle_type} | "
                      f"Plate: {vehicle.license_plate} | Status: {vehicle.status} | "
                      f"Rating: {vehicle.rating:.1f}/5 | Trips: {vehicle.total_trips}\n")
        return result
    
    def display_vehicle_details(self, vehicle_id):
        """
        Display detailed information about a vehicle.
        
        Args:
            vehicle_id: The vehicle ID
            
        Returns:
            String representation of vehicle details
        """
        vehicle = self.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return f"Vehicle with ID {vehicle_id} not found."
        
        return (f"\n=== VEHICLE DETAILS ===\n"
                f"ID: {vehicle.vehicle_id}\n"
                f"Type: {vehicle.vehicle_type}\n"
                f"License Plate: {vehicle.license_plate}\n"
                f"Capacity: {vehicle.capacity} seats\n"
                f"Status: {vehicle.status}\n"
                f"Current Location: {vehicle.current_location}\n"
                f"Rating: {vehicle.rating:.2f}/5\n"
                f"Total Trips: {vehicle.total_trips}\n"
                f"Total Distance: {vehicle.total_distance:.2f} km\n"
                f"Fuel Level: {vehicle.fuel_level:.1f}%\n"
                f"Created At: {vehicle.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    def export_to_dict(self):
        """
        Export all vehicles as dictionaries.
        
        Returns:
            List of vehicle dictionaries
        """
        return [vehicle.to_dict() for vehicle in self.vehicle_list]
    
    def import_from_dict(self, vehicles_data):
        """
        Import vehicles from list of dictionaries.
        
        Args:
            vehicles_data: List of vehicle dictionaries
            
        Returns:
            Number of vehicles imported
        """
        count = 0
        for vehicle_data in vehicles_data:
            if self.add_vehicle(
                vehicle_data['vehicle_id'],
                vehicle_data['vehicle_type'],
                vehicle_data['license_plate'],
                vehicle_data['capacity'],
                vehicle_data.get('current_location', vehicle_data['vehicle_id'])
            ):
                count += 1
        return count
