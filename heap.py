class MinHeap:
    """
    Min Heap implementation.
    Used to find the nearest/best available vehicle.
    Parent is smaller than both children.
    """
    
    def __init__(self):
        """Initialize an empty min heap"""
        self.heap = [0]  # Index 0 is unused, start from index 1
    
    def push(self, value, priority=None):
        """
        Insert a value into the heap.
        
        Args:
            value: The value to insert
            priority: The priority (lower value = higher priority)
                      If None, uses value as priority
        """
        if priority is None:
            priority = value
        
        # Store as tuple (priority, value) for comparison
        self.heap.append((priority, value))
        self._bubble_up(len(self.heap) - 1)
    
    def pop(self):
        """
        Remove and return the element with highest priority (minimum value).
        
        Returns:
            The value with the highest priority, or None if heap is empty
        """
        if len(self.heap) == 1:
            return None
        
        if len(self.heap) == 2:
            return self.heap.pop()[1]
        
        min_value = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        
        return min_value[1]
    
    def peek(self):
        """
        Return the element with highest priority without removing it.
        
        Returns:
            The value with the highest priority, or None if heap is empty
        """
        if len(self.heap) > 1:
            return self.heap[1][1]
        return None
    
    def _bubble_up(self, index):
        """
        Move element up to maintain heap property.
        
        Args:
            index: The index of the element to bubble up
        """
        while index // 2 > 0:
            parent_index = index // 2
            if self.heap[index][0] < self.heap[parent_index][0]:
                # Swap
                self.heap[index], self.heap[parent_index] = \
                    self.heap[parent_index], self.heap[index]
            index = parent_index
    
    def _bubble_down(self, index):
        """
        Move element down to maintain heap property.
        
        Args:
            index: The index of the element to bubble down
        """
        while index * 2 <= len(self.heap) - 1:
            min_child_index = self._find_min_child(index)
            if self.heap[index][0] > self.heap[min_child_index][0]:
                # Swap
                self.heap[index], self.heap[min_child_index] = \
                    self.heap[min_child_index], self.heap[index]
            index = min_child_index
    
    def _find_min_child(self, index):
        """
        Find the index of the smaller child.
        
        Args:
            index: The index of the parent
            
        Returns:
            Index of the smaller child
        """
        left_child_index = index * 2
        right_child_index = index * 2 + 1
        
        if right_child_index > len(self.heap) - 1:
            return left_child_index
        
        if self.heap[left_child_index][0] < self.heap[right_child_index][0]:
            return left_child_index
        return right_child_index
    
    def is_empty(self):
        """
        Check if the heap is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.heap) == 1
    
    def size(self):
        """
        Get the number of elements in the heap.
        
        Returns:
            Number of elements
        """
        return len(self.heap) - 1
    
    def display(self):
        """
        Display all elements in the heap.
        
        Returns:
            List of values in the heap
        """
        return [item[1] for item in self.heap[1:]]
    
    def clear(self):
        """Clear the entire heap"""
        self.heap = [0]


class MaxHeap:
    """
    Max Heap implementation.
    Parent is larger than both children.
    """
    
    def __init__(self):
        """Initialize an empty max heap"""
        self.heap = [0]  # Index 0 is unused, start from index 1
    
    def push(self, value, priority=None):
        """
        Insert a value into the heap.
        
        Args:
            value: The value to insert
            priority: The priority (higher value = higher priority)
        """
        if priority is None:
            priority = value
        
        # Store as tuple (priority, value) for comparison
        self.heap.append((priority, value))
        self._bubble_up(len(self.heap) - 1)
    
    def pop(self):
        """
        Remove and return the element with highest priority (maximum value).
        
        Returns:
            The value with the highest priority, or None if heap is empty
        """
        if len(self.heap) == 1:
            return None
        
        if len(self.heap) == 2:
            return self.heap.pop()[1]
        
        max_value = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        
        return max_value[1]
    
    def peek(self):
        """
        Return the element with highest priority without removing it.
        
        Returns:
            The value with the highest priority, or None if heap is empty
        """
        if len(self.heap) > 1:
            return self.heap[1][1]
        return None
    
    def _bubble_up(self, index):
        """
        Move element up to maintain heap property.
        
        Args:
            index: The index of the element to bubble up
        """
        while index // 2 > 0:
            parent_index = index // 2
            if self.heap[index][0] > self.heap[parent_index][0]:
                # Swap
                self.heap[index], self.heap[parent_index] = \
                    self.heap[parent_index], self.heap[index]
            index = parent_index
    
    def _bubble_down(self, index):
        """
        Move element down to maintain heap property.
        
        Args:
            index: The index of the element to bubble down
        """
        while index * 2 <= len(self.heap) - 1:
            max_child_index = self._find_max_child(index)
            if self.heap[index][0] < self.heap[max_child_index][0]:
                # Swap
                self.heap[index], self.heap[max_child_index] = \
                    self.heap[max_child_index], self.heap[index]
            index = max_child_index
    
    def _find_max_child(self, index):
        """
        Find the index of the larger child.
        
        Args:
            index: The index of the parent
            
        Returns:
            Index of the larger child
        """
        left_child_index = index * 2
        right_child_index = index * 2 + 1
        
        if right_child_index > len(self.heap) - 1:
            return left_child_index
        
        if self.heap[left_child_index][0] > self.heap[right_child_index][0]:
            return left_child_index
        return right_child_index
    
    def is_empty(self):
        """
        Check if the heap is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.heap) == 1
    
    def size(self):
        """
        Get the number of elements in the heap.
        
        Returns:
            Number of elements
        """
        return len(self.heap) - 1
    
    def display(self):
        """
        Display all elements in the heap.
        
        Returns:
            List of values in the heap
        """
        return [item[1] for item in self.heap[1:]]
    
    def clear(self):
        """Clear the entire heap"""
        self.heap = [0]


class NearestVehicleHeap(MinHeap):
    """
    Min Heap subclass for finding the nearest vehicle.
    Priority is distance from passenger location.
    """
    
    def __init__(self):
        """Initialize nearest vehicle heap"""
        super().__init__()
    
    def add_vehicle(self, vehicle_data, distance):
        """
        Add a vehicle with its distance as priority.
        
        Args:
            vehicle_data: The vehicle information
            distance: Distance from passenger (lower = higher priority)
        """
        self.push(vehicle_data, distance)
    
    def get_nearest_vehicle(self):
        """
        Get the nearest available vehicle.
        
        Returns:
            Vehicle data or None if no vehicles available
        """
        return self.pop()
    
    def view_available_vehicles(self):
        """
        View all available vehicles sorted by distance.
        
        Returns:
            List of vehicles
        """
        return self.display()
