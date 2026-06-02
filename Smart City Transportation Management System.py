from city_management import CityManager
from vehicle_management import VehicleManager
from passenger_management import PassengerManager
from stack import TravelHistory
from linked_list import RouteHistory
from graph import RoadNetwork
from dijkstra import RouteOptimizer
from analytics import Analytics
from file_handler import FileHandler
from data_models import RideRequest, Trip
import time
import importlib.util

# Load passenger queue module (has spaces in filename)
spec = importlib.util.spec_from_file_location("passenger_queue", "queue in class method.py")
passenger_queue_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(passenger_queue_module)
PassengerRequestQueue = passenger_queue_module.PassengerRequestQueue

class TransportationManagementSystem:
    """
    Main application class for Smart City Transportation Management System.
    Integrates all modules and manages user interactions.
    """
    
    def __init__(self):
        """Initialize the transportation system"""
        self.city_manager = CityManager()
        self.vehicle_manager = VehicleManager()
        self.passenger_manager = PassengerManager()
        self.road_network = RoadNetwork()
        self.route_optimizer = RouteOptimizer(self.road_network)
        self.travel_history = TravelHistory()
        self.route_history = RouteHistory()
        self.passenger_requests = PassengerRequestQueue()
        self.trips = []
        self.file_handler = FileHandler()
        self.analytics = Analytics(
            self.city_manager, self.vehicle_manager, 
            self.passenger_manager, self.trips
        )
        self.request_counter = 0
        self.trip_counter = 0
        self.running = True
    
    def display_main_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print("  SMART CITY TRANSPORTATION MANAGEMENT SYSTEM")
        print("="*60)
        print("\n1.  City Management")
        print("2.  Road Network")
        print("3.  Vehicle Management")
        print("4.  Passenger Management")
        print("5.  Travel Requests")
        print("6.  Route Search")
        print("7.  Vehicle Assignment")
        print("8.  Travel History")
        print("9.  Analytics")
        print("10. Save Data")
        print("11. Load Data")
        print("12. Exit")
        print("="*60)
    
    def city_management_menu(self):
        """City management submenu"""
        while True:
            print("\n--- CITY MANAGEMENT ---")
            print("1. Add City")
            print("2. Remove City")
            print("3. Display All Cities")
            print("4. Search City")
            print("5. City Autocomplete")
            print("6. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.add_city()
            elif choice == '2':
                self.remove_city()
            elif choice == '3':
                print(self.city_manager.display_cities())
            elif choice == '4':
                self.search_city()
            elif choice == '5':
                self.city_autocomplete()
            elif choice == '6':
                break
            else:
                print("Invalid option!")
    
    def add_city(self):
        """Add a new city"""
        try:
            city_id = input("City ID: ").strip()
            name = input("City Name: ").strip()
            lat = float(input("Latitude: "))
            lon = float(input("Longitude: "))
            pop = int(input("Population: "))
            
            if self.city_manager.add_city(city_id, name, lat, lon, pop):
                print(f"✓ City '{name}' added successfully!")
            else:
                print("✗ City already exists!")
        except ValueError:
            print("✗ Invalid input!")
    
    def remove_city(self):
        """Remove a city"""
        city_id = input("Enter City ID to remove: ").strip()
        if self.city_manager.remove_city(city_id):
            print("✓ City removed successfully!")
        else:
            print("✗ City not found!")
    
    def search_city(self):
        """Search for a city"""
        print("\nSearch by:")
        print("1. City ID")
        print("2. City Name")
        choice = input("Select: ").strip()
        
        if choice == '1':
            city_id = input("Enter City ID: ").strip()
            city = self.city_manager.search_city_by_id(city_id)
            if city:
                print(self.city_manager.display_city_details(city_id))
            else:
                print("✗ City not found!")
        elif choice == '2':
            name = input("Enter City Name: ").strip()
            city = self.city_manager.search_city_by_name(name)
            if city:
                print(self.city_manager.display_city_details(city.city_id))
            else:
                print("✗ City not found!")
    
    def city_autocomplete(self):
        """City name autocomplete"""
        prefix = input("Enter city name prefix: ").strip().lower()
        suggestions = self.city_manager.get_city_suggestions(prefix)
        
        if suggestions:
            print(f"\n--- Suggestions for '{prefix}' ---")
            for city_name, city_obj in suggestions:
                print(f"  • {city_name} (Population: {city_obj.population:,})")
        else:
            print("No suggestions found!")
    
    def road_network_menu(self):
        """Road network submenu"""
        while True:
            print("\n--- ROAD NETWORK ---")
            print("1. Connect Two Cities")
            print("2. View Connected Cities")
            print("3. Display Network")
            print("4. View Distance")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.connect_cities()
            elif choice == '2':
                self.view_connected_cities()
            elif choice == '3':
                self.display_network()
            elif choice == '4':
                self.view_distance()
            elif choice == '5':
                break
            else:
                print("Invalid option!")
    
    def connect_cities(self):
        """Connect two cities with a road"""
        try:
            city1 = input("City 1 ID: ").strip()
            city2 = input("City 2 ID: ").strip()
            distance = float(input("Distance (km): "))
            
            if self.city_manager.search_city_by_id(city1) and \
               self.city_manager.search_city_by_id(city2):
                self.road_network.connect_cities(city1, city2, distance)
                print("✓ Cities connected!")
            else:
                print("✗ One or both cities not found!")
        except ValueError:
            print("✗ Invalid input!")
    
    def view_connected_cities(self):
        """View cities connected to a given city"""
        city_id = input("Enter City ID: ").strip()
        connected = self.road_network.get_connected_cities(city_id)
        
        if connected:
            print(f"\nCities connected to {city_id}:")
            for neighbor in connected:
                distance = self.road_network.get_distance(city_id, neighbor)
                print(f"  • {neighbor} - Distance: {distance} km")
        else:
            print("No connected cities found!")
    
    def display_network(self):
        """Display the road network"""
        network = self.road_network.display()
        print("\n--- ROAD NETWORK ---")
        for city, neighbors in network.items():
            if neighbors:
                print(f"{city} -> {neighbors}")
    
    def view_distance(self):
        """View distance between two cities"""
        try:
            city1 = input("City 1 ID: ").strip()
            city2 = input("City 2 ID: ").strip()
            distance = self.road_network.get_distance(city1, city2)
            
            if distance:
                print(f"Distance from {city1} to {city2}: {distance} km")
            else:
                print("Cities not directly connected!")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def vehicle_management_menu(self):
        """Vehicle management submenu"""
        while True:
            print("\n--- VEHICLE MANAGEMENT ---")
            print("1. Add Vehicle")
            print("2. Remove Vehicle")
            print("3. Display All Vehicles")
            print("4. Search Vehicle")
            print("5. Update Vehicle Status")
            print("6. Sort Vehicles")
            print("7. Vehicle Statistics")
            print("8. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.add_vehicle()
            elif choice == '2':
                self.remove_vehicle()
            elif choice == '3':
                print(self.vehicle_manager.display_vehicles())
            elif choice == '4':
                self.search_vehicle()
            elif choice == '5':
                self.update_vehicle_status()
            elif choice == '6':
                self.sort_vehicles()
            elif choice == '7':
                self.vehicle_statistics()
            elif choice == '8':
                break
            else:
                print("Invalid option!")
    
    def add_vehicle(self):
        """Add a new vehicle"""
        try:
            vehicle_id = input("Vehicle ID: ").strip()
            vehicle_type = input("Vehicle Type (car/bus/taxi): ").strip()
            license_plate = input("License Plate: ").strip()
            capacity = int(input("Seating Capacity: "))
            city_id = input("Current City: ").strip()
            
            if self.vehicle_manager.add_vehicle(
                vehicle_id, vehicle_type, license_plate, capacity, city_id
            ):
                print(f"✓ Vehicle '{vehicle_id}' added successfully!")
            else:
                print("✗ Vehicle already exists!")
        except ValueError:
            print("✗ Invalid input!")
    
    def remove_vehicle(self):
        """Remove a vehicle"""
        vehicle_id = input("Enter Vehicle ID to remove: ").strip()
        if self.vehicle_manager.remove_vehicle(vehicle_id):
            print("✓ Vehicle removed successfully!")
        else:
            print("✗ Vehicle not found!")
    
    def search_vehicle(self):
        """Search for a vehicle"""
        print("\nSearch by:")
        print("1. Vehicle ID")
        print("2. License Plate")
        print("3. Vehicle Type")
        print("4. Status")
        choice = input("Select: ").strip()
        
        if choice == '1':
            vehicle_id = input("Enter Vehicle ID: ").strip()
            vehicle = self.vehicle_manager.search_vehicle_by_id(vehicle_id)
            if vehicle:
                print(self.vehicle_manager.display_vehicle_details(vehicle_id))
            else:
                print("✗ Vehicle not found!")
        elif choice == '2':
            plate = input("Enter License Plate: ").strip()
            vehicle = self.vehicle_manager.search_vehicle_by_license_plate(plate)
            if vehicle:
                print(self.vehicle_manager.display_vehicle_details(vehicle.vehicle_id))
            else:
                print("✗ Vehicle not found!")
        elif choice == '3':
            vehicle_type = input("Enter Vehicle Type: ").strip()
            vehicles = self.vehicle_manager.search_vehicles_by_type(vehicle_type)
            if vehicles:
                for v in vehicles:
                    print(v)
            else:
                print("✗ No vehicles found!")
        elif choice == '4':
            status = input("Enter Status: ").strip()
            vehicles = self.vehicle_manager.search_vehicles_by_status(status)
            if vehicles:
                for v in vehicles:
                    print(v)
            else:
                print("✗ No vehicles found!")
    
    def update_vehicle_status(self):
        """Update vehicle status"""
        vehicle_id = input("Vehicle ID: ").strip()
        print("New Status: (available/busy/maintenance)")
        status = input("Select: ").strip()
        
        if self.vehicle_manager.update_vehicle_status(vehicle_id, status):
            print("✓ Status updated!")
        else:
            print("✗ Vehicle not found!")
    
    def sort_vehicles(self):
        """Sort and display vehicles"""
        print("\nSort by:")
        print("1. Rating")
        print("2. Distance")
        print("3. Number of Trips")
        choice = input("Select: ").strip()
        
        if choice == '1':
            vehicles = self.vehicle_manager.sort_by_rating(reverse=True)
        elif choice == '2':
            vehicles = self.vehicle_manager.sort_by_distance(reverse=True)
        elif choice == '3':
            vehicles = self.vehicle_manager.sort_by_trips(reverse=True)
        else:
            print("Invalid option!")
            return
        
        print("\n--- SORTED VEHICLES ---")
        for v in vehicles[:10]:
            print(v)
    
    def vehicle_statistics(self):
        """Display vehicle statistics"""
        vehicles = self.vehicle_manager.get_best_vehicles(5)
        print("\n--- TOP 5 VEHICLES BY RATING ---")
        for v in vehicles:
            print(f"{v.vehicle_id}: {v.rating:.2f}/5 ({v.total_trips} trips)")
    
    def passenger_management_menu(self):
        """Passenger management submenu"""
        while True:
            print("\n--- PASSENGER MANAGEMENT ---")
            print("1. Add Passenger")
            print("2. Remove Passenger")
            print("3. Display All Passengers")
            print("4. Search Passenger")
            print("5. Passenger Statistics")
            print("6. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.add_passenger()
            elif choice == '2':
                self.remove_passenger()
            elif choice == '3':
                print(self.passenger_manager.display_passengers())
            elif choice == '4':
                self.search_passenger()
            elif choice == '5':
                self.passenger_statistics()
            elif choice == '6':
                break
            else:
                print("Invalid option!")
    
    def add_passenger(self):
        """Add a new passenger"""
        try:
            passenger_id = input("Passenger ID: ").strip()
            name = input("Name: ").strip()
            email = input("Email: ").strip()
            phone = input("Phone: ").strip()
            home_city = input("Home City: ").strip()
            
            if self.passenger_manager.add_passenger(
                passenger_id, name, email, phone, home_city
            ):
                print(f"✓ Passenger '{name}' added successfully!")
            else:
                print("✗ Passenger already exists!")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def remove_passenger(self):
        """Remove a passenger"""
        passenger_id = input("Enter Passenger ID to remove: ").strip()
        if self.passenger_manager.remove_passenger(passenger_id):
            print("✓ Passenger removed successfully!")
        else:
            print("✗ Passenger not found!")
    
    def search_passenger(self):
        """Search for a passenger"""
        print("\nSearch by:")
        print("1. Passenger ID")
        print("2. Name")
        print("3. Email")
        choice = input("Select: ").strip()
        
        if choice == '1':
            passenger_id = input("Enter Passenger ID: ").strip()
            passenger = self.passenger_manager.search_passenger_by_id(passenger_id)
            if passenger:
                print(self.passenger_manager.display_passenger_details(passenger_id))
            else:
                print("✗ Passenger not found!")
        elif choice == '2':
            name = input("Enter Name: ").strip()
            passengers = self.passenger_manager.search_passenger_by_name(name)
            if passengers:
                for p in passengers:
                    print(self.passenger_manager.display_passenger_details(p.passenger_id))
            else:
                print("✗ Passenger not found!")
        elif choice == '3':
            email = input("Enter Email: ").strip()
            passenger = self.passenger_manager.search_passenger_by_email(email)
            if passenger:
                print(self.passenger_manager.display_passenger_details(passenger.passenger_id))
            else:
                print("✗ Passenger not found!")
    
    def passenger_statistics(self):
        """Display passenger statistics"""
        passengers = self.passenger_manager.get_most_active_passengers(5)
        print("\n--- TOP 5 PASSENGERS BY RIDES ---")
        for p in passengers:
            print(f"{p.name}: {p.total_rides} rides, ₹{p.total_spent:.2f} spent")
    
    def travel_requests_menu(self):
        """Travel requests submenu"""
        while True:
            print("\n--- TRAVEL REQUESTS ---")
            print(f"1. Add Ride Request ({self.passenger_requests.request_count()} pending)")
            print("2. View All Requests")
            print("3. Process Request")
            print("4. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.add_ride_request()
            elif choice == '2':
                self.view_all_requests()
            elif choice == '3':
                self.process_request()
            elif choice == '4':
                break
            else:
                print("Invalid option!")
    
    def add_ride_request(self):
        """Add a new ride request"""
        try:
            passenger_id = input("Passenger ID: ").strip()
            source = input("Source City: ").strip()
            destination = input("Destination City: ").strip()
            
            # Verify passenger and cities exist
            if not self.passenger_manager.search_passenger_by_id(passenger_id):
                print("✗ Passenger not found!")
                return
            if not self.city_manager.search_city_by_id(source) or \
               not self.city_manager.search_city_by_id(destination):
                print("✗ One or both cities not found!")
                return
            
            self.request_counter += 1
            request_id = f"REQ{self.request_counter}"
            request = RideRequest(request_id, passenger_id, source, destination)
            self.passenger_requests.add_request(request)
            
            print(f"✓ Ride request '{request_id}' added to queue!")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def view_all_requests(self):
        """View all pending requests"""
        requests = self.passenger_requests.view_all_requests()
        if requests:
            print("\n--- PENDING REQUESTS ---")
            for req in requests:
                print(f"ID: {req.request_id} | Passenger: {req.passenger_id} | "
                      f"{req.source} -> {req.destination}")
        else:
            print("No pending requests!")
    
    def process_request(self):
        """Process the next request"""
        request = self.passenger_requests.process_request()
        if not request:
            print("No pending requests!")
            return
        
        print(f"\n--- PROCESSING REQUEST: {request.request_id} ---")
        print(f"Passenger: {request.passenger_id}")
        print(f"Route: {request.source} -> {request.destination}")
        
        # Find available vehicles in source city
        available = self.vehicle_manager.get_available_vehicles_in_city(request.source)
        if available:
            vehicle = available[0]
            request.assign_vehicle(vehicle.vehicle_id)
            vehicle.update_status('busy')
            print(f"✓ Vehicle '{vehicle.vehicle_id}' assigned!")
        else:
            print("✗ No available vehicles in source city!")
    
    def route_search_menu(self):
        """Route search submenu"""
        while True:
            print("\n--- ROUTE SEARCH ---")
            print("1. BFS Traversal")
            print("2. DFS Traversal")
            print("3. Shortest Path (Dijkstra)")
            print("4. All Connected Cities")
            print("5. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.bfs_traversal()
            elif choice == '2':
                self.dfs_traversal()
            elif choice == '3':
                self.shortest_path()
            elif choice == '4':
                self.all_connected_cities()
            elif choice == '5':
                break
            else:
                print("Invalid option!")
    
    def bfs_traversal(self):
        """BFS traversal of road network"""
        start_city = input("Enter starting city: ").strip()
        result = self.road_network.bfs(start_city)
        
        print(f"\n--- BFS TRAVERSAL from {start_city} ---")
        print(" -> ".join(result))
    
    def dfs_traversal(self):
        """DFS traversal of road network"""
        start_city = input("Enter starting city: ").strip()
        result = self.road_network.dfs(start_city)
        
        print(f"\n--- DFS TRAVERSAL from {start_city} ---")
        print(" -> ".join(result))
    
    def shortest_path(self):
        """Find shortest path using Dijkstra"""
        try:
            source = input("Source city: ").strip()
            destination = input("Destination city: ").strip()
            
            route = self.route_optimizer.get_route_with_time(source, destination)
            
            if route['found']:
                print(f"\n--- SHORTEST ROUTE ---")
                print(f"From: {route['start']}")
                print(f"To: {route['end']}")
                print(f"Path: {' -> '.join(route['path'])}")
                print(f"Distance: {route['distance']} km")
                print(f"Estimated Time: {route['travel_time_minutes']:.1f} minutes")
            else:
                print("✗ No route found!")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def all_connected_cities(self):
        """Show all cities connected from a starting point"""
        start_city = input("Enter starting city: ").strip()
        connected = self.road_network.bfs(start_city)
        
        if connected:
            print(f"\n--- CITIES CONNECTED TO {start_city} (BFS) ---")
            for city in connected:
                print(f"  • {city}")
        else:
            print("No connected cities found!")
    
    def vehicle_assignment_menu(self):
        """Vehicle assignment submenu"""
        while True:
            print("\n--- VEHICLE ASSIGNMENT ---")
            print("1. Find Nearest Vehicle")
            print("2. Get Available Vehicles")
            print("3. Assign Vehicle to City")
            print("4. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.find_nearest_vehicle()
            elif choice == '2':
                self.get_available_vehicles()
            elif choice == '3':
                self.assign_vehicle_to_city()
            elif choice == '4':
                break
            else:
                print("Invalid option!")
    
    def find_nearest_vehicle(self):
        """Find nearest vehicle in a city"""
        city = input("Enter city: ").strip()
        available = self.vehicle_manager.get_available_vehicles_in_city(city)
        
        if available:
            print(f"\n--- AVAILABLE VEHICLES IN {city} ---")
            for v in available:
                print(f"ID: {v.vehicle_id} | Type: {v.vehicle_type} | Rating: {v.rating:.1f}/5")
        else:
            print(f"No available vehicles in {city}!")
    
    def get_available_vehicles(self):
        """Get all available vehicles"""
        available = self.vehicle_manager.get_available_vehicles()
        
        if available:
            print("\n--- ALL AVAILABLE VEHICLES ---")
            for v in available:
                print(f"ID: {v.vehicle_id} | Type: {v.vehicle_type} | Location: {v.current_location}")
        else:
            print("No available vehicles!")
    
    def assign_vehicle_to_city(self):
        """Assign a vehicle to a city"""
        vehicle_id = input("Vehicle ID: ").strip()
        city_id = input("Destination City: ").strip()
        
        if self.vehicle_manager.update_vehicle_location(vehicle_id, city_id):
            print(f"✓ Vehicle assigned to {city_id}!")
        else:
            print("✗ Vehicle not found!")
    
    def travel_history_menu(self):
        """Travel history submenu"""
        while True:
            print("\n--- TRAVEL HISTORY ---")
            print("1. View Trip History")
            print("2. View Route History")
            print("3. Complete a Trip")
            print("4. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.view_trip_history()
            elif choice == '2':
                self.view_route_history()
            elif choice == '3':
                self.complete_trip()
            elif choice == '4':
                break
            else:
                print("Invalid option!")
    
    def view_trip_history(self):
        """View completed trips"""
        if self.trips:
            print("\n--- COMPLETED TRIPS ---")
            for trip in self.trips[-10:]:  # Last 10 trips
                print(f"ID: {trip.trip_id} | Vehicle: {trip.vehicle_id} | "
                      f"Passenger: {trip.passenger_id} | Route: {trip.source} -> {trip.destination} | "
                      f"Fare: ₹{trip.fare:.2f}")
        else:
            print("No trips completed yet!")
    
    def view_route_history(self):
        """View route history"""
        routes = self.route_history.get_all_routes()
        if routes:
            print("\n--- ROUTE HISTORY ---")
            for route in routes:
                print(f"  • {route}")
        else:
            print("No routes in history!")
    
    def complete_trip(self):
        """Record a completed trip"""
        try:
            vehicle_id = input("Vehicle ID: ").strip()
            passenger_id = input("Passenger ID: ").strip()
            source = input("Source City: ").strip()
            destination = input("Destination City: ").strip()
            distance = float(input("Distance (km): "))
            fare = float(input("Fare (₹): "))
            rating = float(input("Passenger Rating (1-5): "))
            
            # Create and store trip
            self.trip_counter += 1
            trip_id = f"TRIP{self.trip_counter}"
            trip = Trip(trip_id, vehicle_id, passenger_id, source, destination, distance, fare)
            self.trips.append(trip)
            
            # Update vehicle and passenger stats
            self.vehicle_manager.complete_trip(vehicle_id, distance, rating)
            self.passenger_manager.record_ride(passenger_id, fare, rating)
            
            # Update vehicle status to available
            self.vehicle_manager.update_vehicle_status(vehicle_id, 'available')
            
            # Add to travel history
            self.travel_history.add_trip(trip.to_dict())
            self.route_history.add_route(trip.to_dict())
            
            print(f"✓ Trip '{trip_id}' recorded successfully!")
        except ValueError:
            print("✗ Invalid input!")
    
    def analytics_menu(self):
        """Analytics submenu"""
        while True:
            print("\n--- ANALYTICS ---")
            print("1. System Overview")
            print("2. Top Vehicles")
            print("3. Top Passengers")
            print("4. Top Routes")
            print("5. Revenue Report")
            print("6. Vehicle Utilization")
            print("7. Full Report")
            print("8. Back to Main Menu")
            
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.show_system_overview()
            elif choice == '2':
                self.show_top_vehicles()
            elif choice == '3':
                self.show_top_passengers()
            elif choice == '4':
                self.show_top_routes()
            elif choice == '5':
                self.show_revenue_report()
            elif choice == '6':
                self.show_vehicle_utilization()
            elif choice == '7':
                print(self.analytics.generate_full_report())
            elif choice == '8':
                break
            else:
                print("Invalid option!")
    
    def show_system_overview(self):
        """Display system overview"""
        overview = self.analytics.get_system_overview()
        print("\n--- SYSTEM OVERVIEW ---")
        for key, value in overview.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
    
    def show_top_vehicles(self):
        """Display top vehicles"""
        vehicles = self.analytics.get_top_vehicles_by_rating(5)
        print("\n--- TOP 5 VEHICLES ---")
        for i, v in enumerate(vehicles, 1):
            print(f"{i}. {v['vehicle_id']} | Rating: {v['rating']}/5 | Trips: {v['total_trips']}")
    
    def show_top_passengers(self):
        """Display top passengers"""
        passengers = self.analytics.get_top_passengers(5)
        print("\n--- TOP 5 PASSENGERS ---")
        for i, p in enumerate(passengers, 1):
            print(f"{i}. {p['name']} | Rides: {p['total_rides']} | Spent: ₹{p['total_spent']}")
    
    def show_top_routes(self):
        """Display top routes"""
        routes = self.analytics.get_top_routes(5)
        print("\n--- TOP 5 ROUTES ---")
        for i, r in enumerate(routes, 1):
            print(f"{i}. {r['route']} | Trips: {r['trips']} | Revenue: ₹{r['total_revenue']}")
    
    def show_revenue_report(self):
        """Display revenue report"""
        report = self.analytics.get_revenue_report()
        print("\n--- REVENUE REPORT ---")
        for key, value in report.items():
            print(f"{key.replace('_', ' ').title()}: ₹{value}" if key != 'total_trips' else f"{key.replace('_', ' ').title()}: {value}")
    
    def show_vehicle_utilization(self):
        """Display vehicle utilization"""
        util = self.analytics.get_vehicle_utilization()
        print("\n--- VEHICLE UTILIZATION ---")
        print(f"Total Vehicles: {util['total_vehicles']}")
        print(f"Available: {util['available']}")
        print(f"Busy: {util['busy']}")
        print(f"In Maintenance: {util['in_maintenance']}")
        print(f"Utilization Rate: {util['utilization_rate']}%")
    
    def save_data(self):
        """Save all system data"""
        print("\nSaving data...")
        results = self.file_handler.save_all_data(
            self.city_manager, self.vehicle_manager, self.passenger_manager,
            self.trips, self.road_network
        )
        
        print("\n--- SAVE RESULTS ---")
        print(f"Cities: {'✓' if results['cities'] else '✗'}")
        print(f"Vehicles: {'✓' if results['vehicles'] else '✗'}")
        print(f"Passengers: {'✓' if results['passengers'] else '✗'}")
        print(f"Trips: {'✓' if results['trips'] else '✗'}")
        print(f"Routes: {'✓' if results['routes'] else '✗'}")
        print(f"Saved at: {results['timestamp']}")
    
    def load_data(self):
        """Load system data"""
        print("\nLoading data...")
        results = self.file_handler.load_all_data(
            self.city_manager, self.vehicle_manager, self.passenger_manager,
            self.road_network
        )
        
        print("\n--- LOAD RESULTS ---")
        print(f"Cities loaded: {results['cities']}")
        print(f"Vehicles loaded: {results['vehicles']}")
        print(f"Passengers loaded: {results['passengers']}")
        print(f"Routes loaded: {results['routes']}")
        print(f"Loaded at: {results['timestamp']}")
    
    def initialize_sample_data(self):
        """Initialize system with sample data"""
        # Add sample cities
        self.city_manager.add_city('C1', 'Mumbai', 19.0760, 72.8777, 20000000)
        self.city_manager.add_city('C2', 'Delhi', 28.7041, 77.1025, 16000000)
        self.city_manager.add_city('C3', 'Bangalore', 12.9716, 77.5946, 8000000)
        self.city_manager.add_city('C4', 'Chennai', 13.0827, 80.2707, 7000000)
        self.city_manager.add_city('C5', 'Kolkata', 22.5726, 88.3639, 14000000)
        
        # Add sample vehicles
        self.vehicle_manager.add_vehicle('V1', 'car', 'MH-01-AB-1234', 4, 'C1')
        self.vehicle_manager.add_vehicle('V2', 'bus', 'MH-02-CD-5678', 45, 'C1')
        self.vehicle_manager.add_vehicle('V3', 'taxi', 'DL-03-EF-9012', 4, 'C2')
        self.vehicle_manager.add_vehicle('V4', 'car', 'KA-04-GH-3456', 4, 'C3')
        self.vehicle_manager.add_vehicle('V5', 'bus', 'TN-05-IJ-7890', 45, 'C4')
        
        # Add sample passengers
        self.passenger_manager.add_passenger('P1', 'Raj Kumar', 'raj@email.com', '9876543210', 'C1')
        self.passenger_manager.add_passenger('P2', 'Priya Singh', 'priya@email.com', '9876543211', 'C2')
        self.passenger_manager.add_passenger('P3', 'Ahmed Ali', 'ahmed@email.com', '9876543212', 'C3')
        self.passenger_manager.add_passenger('P4', 'Anaya Patel', 'anaya@email.com', '9876543213', 'C4')
        self.passenger_manager.add_passenger('P5', 'Arjun Das', 'arjun@email.com', '9876543214', 'C5')
        
        # Add sample road network
        self.road_network.connect_cities('C1', 'C2', 1400)
        self.road_network.connect_cities('C1', 'C3', 1200)
        self.road_network.connect_cities('C2', 'C3', 2200)
        self.road_network.connect_cities('C2', 'C5', 1900)
        self.road_network.connect_cities('C3', 'C4', 350)
        self.road_network.connect_cities('C4', 'C5', 1600)
        
        print("\n✓ Sample data initialized successfully!")
    
    def run(self):
        """Run the main application"""
        print("\n" + "="*60)
        print("Welcome to Smart City Transportation Management System")
        print("="*60)
        
        # Ask if user wants sample data
        choice = input("\nLoad sample data? (y/n): ").strip().lower()
        if choice == 'y':
            self.initialize_sample_data()
        
        while self.running:
            self.display_main_menu()
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.city_management_menu()
            elif choice == '2':
                self.road_network_menu()
            elif choice == '3':
                self.vehicle_management_menu()
            elif choice == '4':
                self.passenger_management_menu()
            elif choice == '5':
                self.travel_requests_menu()
            elif choice == '6':
                self.route_search_menu()
            elif choice == '7':
                self.vehicle_assignment_menu()
            elif choice == '8':
                self.travel_history_menu()
            elif choice == '9':
                self.analytics_menu()
            elif choice == '10':
                self.save_data()
            elif choice == '11':
                self.load_data()
            elif choice == '12':
                print("\nThank you for using Smart City Transportation Management System!")
                print("Exiting...\n")
                self.running = False
            else:
                print("Invalid option!")


def main():
    """Main entry point"""
    system = TransportationManagementSystem()
    system.run()


if __name__ == "__main__":
    main()
