from data_models import Passenger
from searching import SearchingAlgorithms
from sorting import SortingAlgorithms

class PassengerManager:
    """
    Manages passengers in the transportation system.
    Handles passenger registration, searching, and analytics.
    """
    
    def __init__(self):
        """Initialize the passenger manager"""
        self.passengers = {}  # Dictionary for quick access
        self.passenger_list = []  # List for iteration
        self.search_algorithms = SearchingAlgorithms()
        self.sorting_algorithms = SortingAlgorithms()
    
    def add_passenger(self, passenger_id, name, email, phone, home_city):
        """
        Add a new passenger to the system.
        
        Args:
            passenger_id: Unique passenger identifier
            name: Passenger's name
            email: Email address
            phone: Phone number
            home_city: Home city
            
        Returns:
            True if successful, False if passenger already exists
        """
        if passenger_id in self.passengers:
            return False
        
        passenger = Passenger(passenger_id, name, email, phone, home_city)
        self.passengers[passenger_id] = passenger
        self.passenger_list.append(passenger)
        
        return True
    
    def remove_passenger(self, passenger_id):
        """
        Remove a passenger from the system.
        
        Args:
            passenger_id: ID of the passenger to remove
            
        Returns:
            True if successful, False if passenger not found
        """
        if passenger_id not in self.passengers:
            return False
        
        passenger = self.passengers[passenger_id]
        del self.passengers[passenger_id]
        self.passenger_list.remove(passenger)
        
        return True
    
    def search_passenger_by_id(self, passenger_id):
        """
        Search for a passenger by ID (O(1) using dictionary).
        
        Args:
            passenger_id: The passenger ID
            
        Returns:
            Passenger object if found, None otherwise
        """
        return self.passengers.get(passenger_id, None)
    
    def search_passenger_by_name(self, name):
        """
        Search for a passenger by name using linear search.
        
        Args:
            name: The passenger name
            
        Returns:
            List of passengers with that name
        """
        indices = self.search_algorithms.linear_search_all(
            self.passenger_list, name,
            key=lambda p: p.name
        )
        
        return [self.passenger_list[i] for i in indices]
    
    def search_passenger_by_email(self, email):
        """
        Search for a passenger by email.
        
        Args:
            email: The email address
            
        Returns:
            Passenger object if found, None otherwise
        """
        index = self.search_algorithms.linear_search(
            self.passenger_list, email,
            key=lambda p: p.email
        )
        
        if index != -1:
            return self.passenger_list[index]
        return None
    
    def search_passenger_by_phone(self, phone):
        """
        Search for a passenger by phone number.
        
        Args:
            phone: The phone number
            
        Returns:
            Passenger object if found, None otherwise
        """
        index = self.search_algorithms.linear_search(
            self.passenger_list, phone,
            key=lambda p: p.phone
        )
        
        if index != -1:
            return self.passenger_list[index]
        return None
    
    def search_passengers_by_city(self, home_city):
        """
        Get all passengers from a specific city.
        
        Args:
            home_city: The home city
            
        Returns:
            List of passengers from that city
        """
        return [p for p in self.passenger_list if p.home_city == home_city]
    
    def get_all_passengers(self):
        """
        Get all passengers in the system.
        
        Returns:
            List of all passengers
        """
        return self.passenger_list.copy()
    
    def get_passenger_count(self):
        """
        Get the total number of passengers.
        
        Returns:
            Number of passengers
        """
        return len(self.passengers)
    
    def record_ride(self, passenger_id, cost, rating):
        """
        Record a completed ride for a passenger.
        
        Args:
            passenger_id: The passenger ID
            cost: Ride cost
            rating: Ride rating given by passenger
            
        Returns:
            True if successful, False otherwise
        """
        passenger = self.search_passenger_by_id(passenger_id)
        if not passenger:
            return False
        
        passenger.add_ride(cost, rating)
        return True
    
    def sort_by_rides(self, reverse=True):
        """
        Sort passengers by number of rides.
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of passengers sorted by rides
        """
        return self.sorting_algorithms.merge_sort(
            self.passenger_list,
            key=lambda p: p.total_rides,
            reverse=reverse
        )
    
    def sort_by_spending(self, reverse=True):
        """
        Sort passengers by total spending.
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of passengers sorted by spending
        """
        return self.sorting_algorithms.quick_sort(
            self.passenger_list,
            key=lambda p: p.total_spent,
            reverse=reverse
        )
    
    def sort_by_rating(self, reverse=True):
        """
        Sort passengers by average rating.
        
        Args:
            reverse: Sort in descending order if True
            
        Returns:
            List of passengers sorted by rating
        """
        return self.sorting_algorithms.heap_sort(
            self.passenger_list,
            key=lambda p: p.average_rating,
            reverse=reverse
        )
    
    def get_most_active_passengers(self, count=10):
        """
        Get the most active passengers (by number of rides).
        
        Args:
            count: Number of passengers to return
            
        Returns:
            List of most active passengers
        """
        sorted_passengers = self.sort_by_rides(reverse=True)
        return sorted_passengers[:count]
    
    def get_top_spenders(self, count=10):
        """
        Get the top spending passengers.
        
        Args:
            count: Number of passengers to return
            
        Returns:
            List of top spenders
        """
        sorted_passengers = self.sort_by_spending(reverse=True)
        return sorted_passengers[:count]
    
    def get_best_rated_passengers(self, count=10):
        """
        Get the best-rated passengers.
        
        Args:
            count: Number of passengers to return
            
        Returns:
            List of best-rated passengers
        """
        sorted_passengers = self.sort_by_rating(reverse=True)
        return sorted_passengers[:count]
    
    def update_passenger_email(self, passenger_id, new_email):
        """
        Update a passenger's email.
        
        Args:
            passenger_id: The passenger ID
            new_email: New email address
            
        Returns:
            True if successful, False otherwise
        """
        passenger = self.search_passenger_by_id(passenger_id)
        if not passenger:
            return False
        
        passenger.email = new_email
        return True
    
    def update_passenger_phone(self, passenger_id, new_phone):
        """
        Update a passenger's phone number.
        
        Args:
            passenger_id: The passenger ID
            new_phone: New phone number
            
        Returns:
            True if successful, False otherwise
        """
        passenger = self.search_passenger_by_id(passenger_id)
        if not passenger:
            return False
        
        passenger.phone = new_phone
        return True
    
    def get_passengers_by_ride_range(self, min_rides, max_rides):
        """
        Get passengers within a specific ride count range.
        
        Args:
            min_rides: Minimum number of rides
            max_rides: Maximum number of rides
            
        Returns:
            List of passengers in that range
        """
        return [p for p in self.passenger_list 
                if min_rides <= p.total_rides <= max_rides]
    
    def get_passenger_stats(self, passenger_id):
        """
        Get comprehensive statistics for a passenger.
        
        Args:
            passenger_id: The passenger ID
            
        Returns:
            Dictionary with passenger statistics
        """
        passenger = self.search_passenger_by_id(passenger_id)
        if not passenger:
            return None
        
        avg_cost_per_ride = (passenger.total_spent / passenger.total_rides 
                            if passenger.total_rides > 0 else 0)
        
        return {
            'passenger_id': passenger.passenger_id,
            'name': passenger.name,
            'total_rides': passenger.total_rides,
            'total_spent': round(passenger.total_spent, 2),
            'average_cost_per_ride': round(avg_cost_per_ride, 2),
            'average_rating': round(passenger.average_rating, 2),
            'home_city': passenger.home_city
        }
    
    def display_passengers(self):
        """
        Display all passengers in a formatted way.
        
        Returns:
            String representation of all passengers
        """
        if not self.passenger_list:
            return "No passengers in the system."
        
        result = "\n=== ALL PASSENGERS ===\n"
        for passenger in self.passenger_list:
            result += (f"ID: {passenger.passenger_id} | Name: {passenger.name} | "
                      f"Email: {passenger.email} | Rides: {passenger.total_rides} | "
                      f"Spent: ₹{passenger.total_spent:.2f}\n")
        return result
    
    def display_passenger_details(self, passenger_id):
        """
        Display detailed information about a passenger.
        
        Args:
            passenger_id: The passenger ID
            
        Returns:
            String representation of passenger details
        """
        passenger = self.search_passenger_by_id(passenger_id)
        if not passenger:
            return f"Passenger with ID {passenger_id} not found."
        
        return (f"\n=== PASSENGER DETAILS ===\n"
                f"ID: {passenger.passenger_id}\n"
                f"Name: {passenger.name}\n"
                f"Email: {passenger.email}\n"
                f"Phone: {passenger.phone}\n"
                f"Home City: {passenger.home_city}\n"
                f"Total Rides: {passenger.total_rides}\n"
                f"Total Spent: ₹{passenger.total_spent:.2f}\n"
                f"Average Rating: {passenger.average_rating:.2f}/5\n"
                f"Created At: {passenger.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    def export_to_dict(self):
        """
        Export all passengers as dictionaries.
        
        Returns:
            List of passenger dictionaries
        """
        return [passenger.to_dict() for passenger in self.passenger_list]
    
    def import_from_dict(self, passengers_data):
        """
        Import passengers from list of dictionaries.
        
        Args:
            passengers_data: List of passenger dictionaries
            
        Returns:
            Number of passengers imported
        """
        count = 0
        for passenger_data in passengers_data:
            if self.add_passenger(
                passenger_data['passenger_id'],
                passenger_data['name'],
                passenger_data['email'],
                passenger_data['phone'],
                passenger_data['home_city']
            ):
                count += 1
        return count
