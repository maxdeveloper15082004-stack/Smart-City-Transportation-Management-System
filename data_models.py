from datetime import datetime

class City:
    """
    Represents a city in the transportation network.
    """
    
    def __init__(self, city_id, name, latitude, longitude, population):
        """
        Initialize a city.
        
        Args:
            city_id: Unique city identifier
            name: Name of the city
            latitude: Geographic latitude
            longitude: Geographic longitude
            population: City population
        """
        self.city_id = city_id
        self.name = name
        self.latitude = latitude
        self.longitude = longitude
        self.population = population
        self.created_at = datetime.now()
    
    def __str__(self):
        return f"City({self.city_id}, {self.name}, Population: {self.population})"
    
    def __repr__(self):
        return self.__str__()
    
    def to_dict(self):
        """Convert city to dictionary"""
        return {
            'city_id': self.city_id,
            'name': self.name,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'population': self.population,
            'created_at': self.created_at.isoformat()
        }


class Vehicle:
    """
    Represents a vehicle in the transportation system.
    """
    
    STATUSES = ['available', 'busy', 'maintenance']
    
    def __init__(self, vehicle_id, vehicle_type, license_plate, capacity, city_id):
        """
        Initialize a vehicle.
        
        Args:
            vehicle_id: Unique vehicle identifier
            vehicle_type: Type of vehicle (car, bus, taxi)
            license_plate: License plate number
            capacity: Seating capacity
            city_id: Current city location
        """
        self.vehicle_id = vehicle_id
        self.vehicle_type = vehicle_type
        self.license_plate = license_plate
        self.capacity = capacity
        self.city_id = city_id
        self.status = 'available'
        self.current_location = city_id
        self.rating = 5.0
        self.total_trips = 0
        self.total_distance = 0.0
        self.fuel_level = 100.0
        self.created_at = datetime.now()
    
    def __str__(self):
        return (f"Vehicle({self.vehicle_id}, {self.vehicle_type}, "
                f"{self.license_plate}, Status: {self.status})")
    
    def __repr__(self):
        return self.__str__()
    
    def update_status(self, new_status):
        """Update vehicle status"""
        if new_status in self.STATUSES:
            self.status = new_status
            return True
        return False
    
    def update_location(self, city_id):
        """Update vehicle location"""
        self.current_location = city_id
    
    def add_distance(self, distance):
        """Add distance traveled"""
        self.total_distance += distance
        # Simulate fuel consumption (0.05 fuel per km)
        self.fuel_level = max(0, self.fuel_level - (distance * 0.05))
    
    def complete_trip(self, rating):
        """Record a completed trip"""
        self.total_trips += 1
        # Update rating (weighted average)
        self.rating = ((self.rating * (self.total_trips - 1)) + rating) / self.total_trips
    
    def refuel(self):
        """Refuel the vehicle"""
        self.fuel_level = 100.0
    
    def to_dict(self):
        """Convert vehicle to dictionary"""
        return {
            'vehicle_id': self.vehicle_id,
            'vehicle_type': self.vehicle_type,
            'license_plate': self.license_plate,
            'capacity': self.capacity,
            'status': self.status,
            'current_location': self.current_location,
            'rating': round(self.rating, 2),
            'total_trips': self.total_trips,
            'total_distance': round(self.total_distance, 2),
            'fuel_level': round(self.fuel_level, 2),
            'created_at': self.created_at.isoformat()
        }


class Passenger:
    """
    Represents a passenger in the transportation system.
    """
    
    def __init__(self, passenger_id, name, email, phone, home_city):
        """
        Initialize a passenger.
        
        Args:
            passenger_id: Unique passenger identifier
            name: Passenger's name
            email: Email address
            phone: Phone number
            home_city: Home city
        """
        self.passenger_id = passenger_id
        self.name = name
        self.email = email
        self.phone = phone
        self.home_city = home_city
        self.total_rides = 0
        self.total_spent = 0.0
        self.average_rating = 0.0
        self.created_at = datetime.now()
    
    def __str__(self):
        return f"Passenger({self.passenger_id}, {self.name}, {self.email})"
    
    def __repr__(self):
        return self.__str__()
    
    def add_ride(self, cost, rating):
        """Record a completed ride"""
        self.total_rides += 1
        self.total_spent += cost
        # Update average rating
        self.average_rating = (
            (self.average_rating * (self.total_rides - 1)) + rating
        ) / self.total_rides
    
    def to_dict(self):
        """Convert passenger to dictionary"""
        return {
            'passenger_id': self.passenger_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'home_city': self.home_city,
            'total_rides': self.total_rides,
            'total_spent': round(self.total_spent, 2),
            'average_rating': round(self.average_rating, 2),
            'created_at': self.created_at.isoformat()
        }


class RideRequest:
    """
    Represents a passenger's ride request.
    """
    
    STATUSES = ['pending', 'assigned', 'in_progress', 'completed', 'cancelled']
    
    def __init__(self, request_id, passenger_id, source_city, destination_city):
        """
        Initialize a ride request.
        
        Args:
            request_id: Unique request identifier
            passenger_id: Passenger requesting the ride
            source_city: Starting city
            destination_city: Destination city
        """
        self.request_id = request_id
        self.passenger_id = passenger_id
        self.source_city = source_city
        self.destination_city = destination_city
        self.vehicle_id = None
        self.status = 'pending'
        self.fare = 0.0
        self.created_at = datetime.now()
        self.completed_at = None
    
    def __str__(self):
        return (f"RideRequest({self.request_id}, Passenger: {self.passenger_id}, "
                f"{self.source_city} -> {self.destination_city}, Status: {self.status})")
    
    def __repr__(self):
        return self.__str__()
    
    def assign_vehicle(self, vehicle_id):
        """Assign a vehicle to this request"""
        self.vehicle_id = vehicle_id
        self.status = 'assigned'
    
    def start_ride(self):
        """Start the ride"""
        if self.status == 'assigned':
            self.status = 'in_progress'
            return True
        return False
    
    def complete_ride(self, fare):
        """Complete the ride"""
        self.status = 'completed'
        self.fare = fare
        self.completed_at = datetime.now()
    
    def cancel_ride(self):
        """Cancel the ride"""
        self.status = 'cancelled'
        self.completed_at = datetime.now()
    
    def to_dict(self):
        """Convert request to dictionary"""
        return {
            'request_id': self.request_id,
            'passenger_id': self.passenger_id,
            'source_city': self.source_city,
            'destination_city': self.destination_city,
            'vehicle_id': self.vehicle_id,
            'status': self.status,
            'fare': round(self.fare, 2),
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }


class Trip:
    """
    Represents a completed trip.
    """
    
    def __init__(self, trip_id, vehicle_id, passenger_id, source, destination, distance, fare):
        """
        Initialize a trip.
        
        Args:
            trip_id: Unique trip identifier
            vehicle_id: Vehicle used
            passenger_id: Passenger who took the trip
            source: Source city
            destination: Destination city
            distance: Distance traveled
            fare: Fare charged
        """
        self.trip_id = trip_id
        self.vehicle_id = vehicle_id
        self.passenger_id = passenger_id
        self.source = source
        self.destination = destination
        self.distance = distance
        self.fare = fare
        self.timestamp = datetime.now()
    
    def __str__(self):
        return (f"Trip({self.trip_id}, Vehicle: {self.vehicle_id}, "
                f"Passenger: {self.passenger_id}, {self.source} -> {self.destination})")
    
    def __repr__(self):
        return self.__str__()
    
    def to_dict(self):
        """Convert trip to dictionary"""
        return {
            'trip_id': self.trip_id,
            'vehicle_id': self.vehicle_id,
            'passenger_id': self.passenger_id,
            'source': self.source,
            'destination': self.destination,
            'distance': round(self.distance, 2),
            'fare': round(self.fare, 2),
            'timestamp': self.timestamp.isoformat()
        }
