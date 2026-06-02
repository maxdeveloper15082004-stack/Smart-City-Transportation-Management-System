from sorting import SortingAlgorithms

class Analytics:
    """
    Analytics engine for the transportation system.
    Provides various reports and statistics.
    """
    
    def __init__(self, city_manager, vehicle_manager, passenger_manager, trips):
        """
        Initialize analytics engine.
        
        Args:
            city_manager: City management system
            vehicle_manager: Vehicle management system
            passenger_manager: Passenger management system
            trips: List of completed trips
        """
        self.city_manager = city_manager
        self.vehicle_manager = vehicle_manager
        self.passenger_manager = passenger_manager
        self.trips = trips
        self.sorting_algorithms = SortingAlgorithms()
    
    def get_system_overview(self):
        """
        Get overall system overview.
        
        Returns:
            Dictionary with system statistics
        """
        return {
            'total_cities': self.city_manager.get_cities_count(),
            'total_vehicles': self.vehicle_manager.get_vehicle_count(),
            'total_passengers': self.passenger_manager.get_passenger_count(),
            'total_trips': len(self.trips),
            'available_vehicles': len(self.vehicle_manager.get_available_vehicles()),
            'total_distance_covered': self._calculate_total_distance(),
            'total_revenue': self._calculate_total_revenue()
        }
    
    def _calculate_total_distance(self):
        """Calculate total distance covered by all vehicles"""
        total = 0
        for vehicle in self.vehicle_manager.get_all_vehicles():
            total += vehicle.total_distance
        return round(total, 2)
    
    def _calculate_total_revenue(self):
        """Calculate total revenue from all trips"""
        return round(sum(trip.fare for trip in self.trips), 2)
    
    def get_top_vehicles_by_rating(self, count=10):
        """
        Get top-rated vehicles.
        
        Args:
            count: Number of vehicles to return
            
        Returns:
            List of top vehicles
        """
        vehicles = self.vehicle_manager.get_best_vehicles(count)
        return [
            {
                'vehicle_id': v.vehicle_id,
                'vehicle_type': v.vehicle_type,
                'rating': round(v.rating, 2),
                'total_trips': v.total_trips
            }
            for v in vehicles
        ]
    
    def get_top_vehicles_by_distance(self, count=10):
        """
        Get vehicles that covered most distance.
        
        Args:
            count: Number of vehicles to return
            
        Returns:
            List of vehicles sorted by distance
        """
        sorted_vehicles = self.vehicle_manager.sort_by_distance(reverse=True)
        return [
            {
                'vehicle_id': v.vehicle_id,
                'vehicle_type': v.vehicle_type,
                'distance': round(v.total_distance, 2),
                'total_trips': v.total_trips
            }
            for v in sorted_vehicles[:count]
        ]
    
    def get_busiest_cities(self):
        """
        Get cities sorted by number of vehicles.
        
        Returns:
            List of cities with vehicle count
        """
        city_vehicles = {}
        for vehicle in self.vehicle_manager.get_all_vehicles():
            city = vehicle.current_location
            city_vehicles[city] = city_vehicles.get(city, 0) + 1
        
        # Sort by vehicle count
        sorted_cities = sorted(city_vehicles.items(), key=lambda x: x[1], reverse=True)
        
        return [
            {
                'city': city,
                'vehicles_count': count
            }
            for city, count in sorted_cities
        ]
    
    def get_top_passengers(self, count=10):
        """
        Get most active passengers.
        
        Args:
            count: Number of passengers to return
            
        Returns:
            List of top passengers
        """
        passengers = self.passenger_manager.get_most_active_passengers(count)
        return [
            {
                'passenger_id': p.passenger_id,
                'name': p.name,
                'total_rides': p.total_rides,
                'total_spent': round(p.total_spent, 2),
                'average_rating': round(p.average_rating, 2)
            }
            for p in passengers
        ]
    
    def get_top_routes(self, count=10):
        """
        Get most used routes.
        
        Args:
            count: Number of routes to return
            
        Returns:
            List of top routes
        """
        route_stats = {}
        for trip in self.trips:
            route = f"{trip.source} -> {trip.destination}"
            if route not in route_stats:
                route_stats[route] = {
                    'count': 0,
                    'total_distance': 0,
                    'total_revenue': 0
                }
            route_stats[route]['count'] += 1
            route_stats[route]['total_distance'] += trip.distance
            route_stats[route]['total_revenue'] += trip.fare
        
        # Sort by trip count
        sorted_routes = sorted(
            route_stats.items(),
            key=lambda x: x[1]['count'],
            reverse=True
        )
        
        return [
            {
                'route': route,
                'trips': stats['count'],
                'total_distance': round(stats['total_distance'], 2),
                'total_revenue': round(stats['total_revenue'], 2),
                'avg_distance': round(stats['total_distance'] / stats['count'], 2) if stats['count'] > 0 else 0
            }
            for route, stats in sorted_routes[:count]
        ]
    
    def get_vehicle_statistics(self, vehicle_id):
        """
        Get detailed statistics for a vehicle.
        
        Args:
            vehicle_id: The vehicle ID
            
        Returns:
            Dictionary with vehicle statistics
        """
        vehicle = self.vehicle_manager.search_vehicle_by_id(vehicle_id)
        if not vehicle:
            return None
        
        vehicle_trips = [t for t in self.trips if t.vehicle_id == vehicle_id]
        total_trip_revenue = sum(t.fare for t in vehicle_trips)
        
        return {
            'vehicle_id': vehicle.vehicle_id,
            'vehicle_type': vehicle.vehicle_type,
            'status': vehicle.status,
            'rating': round(vehicle.rating, 2),
            'total_trips': vehicle.total_trips,
            'total_distance': round(vehicle.total_distance, 2),
            'fuel_level': round(vehicle.fuel_level, 2),
            'avg_distance_per_trip': round(
                vehicle.total_distance / vehicle.total_trips, 2
            ) if vehicle.total_trips > 0 else 0,
            'total_revenue_generated': round(total_trip_revenue, 2),
            'avg_rating_per_trip': round(
                vehicle.rating, 2
            )
        }
    
    def get_passenger_statistics(self, passenger_id):
        """
        Get detailed statistics for a passenger.
        
        Args:
            passenger_id: The passenger ID
            
        Returns:
            Dictionary with passenger statistics
        """
        passenger = self.passenger_manager.search_passenger_by_id(passenger_id)
        if not passenger:
            return None
        
        passenger_trips = [t for t in self.trips if t.passenger_id == passenger_id]
        
        return {
            'passenger_id': passenger.passenger_id,
            'name': passenger.name,
            'total_rides': passenger.total_rides,
            'total_spent': round(passenger.total_spent, 2),
            'avg_spent_per_ride': round(
                passenger.total_spent / passenger.total_rides, 2
            ) if passenger.total_rides > 0 else 0,
            'average_rating': round(passenger.average_rating, 2),
            'total_distance_traveled': round(
                sum(t.distance for t in passenger_trips), 2
            )
        }
    
    def get_revenue_report(self):
        """
        Get detailed revenue report.
        
        Returns:
            Dictionary with revenue statistics
        """
        total_revenue = 0
        trip_count = 0
        
        for trip in self.trips:
            total_revenue += trip.fare
            trip_count += 1
        
        avg_revenue_per_trip = total_revenue / trip_count if trip_count > 0 else 0
        
        return {
            'total_trips': trip_count,
            'total_revenue': round(total_revenue, 2),
            'average_revenue_per_trip': round(avg_revenue_per_trip, 2),
            'total_distance_covered': round(self._calculate_total_distance(), 2),
            'revenue_per_km': round(
                total_revenue / self._calculate_total_distance(), 2
            ) if self._calculate_total_distance() > 0 else 0
        }
    
    def get_vehicle_utilization(self):
        """
        Get vehicle utilization statistics.
        
        Returns:
            Dictionary with utilization stats
        """
        total_vehicles = self.vehicle_manager.get_vehicle_count()
        available = len(self.vehicle_manager.get_available_vehicles())
        busy = len(self.vehicle_manager.search_vehicles_by_status('busy'))
        maintenance = len(self.vehicle_manager.search_vehicles_by_status('maintenance'))
        
        return {
            'total_vehicles': total_vehicles,
            'available': available,
            'busy': busy,
            'in_maintenance': maintenance,
            'utilization_rate': round(
                (busy / total_vehicles * 100) if total_vehicles > 0 else 0, 2
            )
        }
    
    def generate_full_report(self):
        """
        Generate a comprehensive system report.
        
        Returns:
            Formatted report string
        """
        report = "\n" + "="*60
        report += "\n  SMART CITY TRANSPORTATION SYSTEM - FULL REPORT\n"
        report += "="*60 + "\n"
        
        # Overview
        overview = self.get_system_overview()
        report += f"\n--- SYSTEM OVERVIEW ---\n"
        report += f"Total Cities: {overview['total_cities']}\n"
        report += f"Total Vehicles: {overview['total_vehicles']}\n"
        report += f"Total Passengers: {overview['total_passengers']}\n"
        report += f"Total Trips: {overview['total_trips']}\n"
        report += f"Available Vehicles: {overview['available_vehicles']}\n"
        report += f"Total Distance Covered: {overview['total_distance_covered']} km\n"
        report += f"Total Revenue: ₹{overview['total_revenue']}\n"
        
        # Revenue Report
        revenue = self.get_revenue_report()
        report += f"\n--- REVENUE REPORT ---\n"
        report += f"Average Revenue per Trip: ₹{revenue['average_revenue_per_trip']}\n"
        report += f"Revenue per KM: ₹{revenue['revenue_per_km']}\n"
        
        # Vehicle Utilization
        utilization = self.get_vehicle_utilization()
        report += f"\n--- VEHICLE UTILIZATION ---\n"
        report += f"Vehicles in Use: {utilization['busy']}\n"
        report += f"Utilization Rate: {utilization['utilization_rate']}%\n"
        
        # Top Routes
        report += f"\n--- TOP 5 ROUTES ---\n"
        top_routes = self.get_top_routes(5)
        for i, route in enumerate(top_routes, 1):
            report += (f"{i}. {route['route']}: {route['trips']} trips, "
                      f"₹{route['total_revenue']} revenue\n")
        
        # Top Vehicles
        report += f"\n--- TOP 5 VEHICLES BY RATING ---\n"
        top_vehicles = self.get_top_vehicles_by_rating(5)
        for i, vehicle in enumerate(top_vehicles, 1):
            report += (f"{i}. {vehicle['vehicle_id']}: {vehicle['rating']}/5, "
                      f"{vehicle['total_trips']} trips\n")
        
        report += "\n" + "="*60 + "\n"
        return report
