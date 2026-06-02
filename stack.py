class Stack:
    """
    Stack implementation using a list.
    Used to store travel history and completed trips.
    """
    
    def __init__(self):
        """Initialize an empty stack"""
        self.items = []
    
    def push(self, item):
        """
        Add an item to the top of the stack.
        
        Args:
            item: The item to be added
        """
        self.items.append(item)
    
    def pop(self):
        """
        Remove and return the top item from the stack.
        
        Returns:
            The top item or None if stack is empty
        """
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """
        Return the top item without removing it.
        
        Returns:
            The top item or None if stack is empty
        """
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """
        Check if the stack is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the size of the stack.
        
        Returns:
            Number of items in the stack
        """
        return len(self.items)
    
    def display(self):
        """
        Display all items in the stack (top to bottom).
        
        Returns:
            List of items from top to bottom
        """
        return self.items[::-1]
    
    def clear(self):
        """Clear the entire stack"""
        self.items.clear()


class TravelHistory(Stack):
    """
    Stack subclass for storing travel history.
    Each travel record is a dictionary containing trip details.
    """
    
    def __init__(self):
        """Initialize travel history"""
        super().__init__()
    
    def add_trip(self, trip_info):
        """
        Add a completed trip to history.
        
        Args:
            trip_info (dict): Dictionary containing trip details
        """
        self.push(trip_info)
    
    def get_last_trip(self):
        """
        Get the last completed trip.
        
        Returns:
            Last trip details or None
        """
        return self.peek()
    
    def undo_last_trip(self):
        """
        Remove and return the last trip.
        
        Returns:
            The removed trip or None
        """
        return self.pop()
    
    def view_history(self):
        """
        Display all trips in chronological order (most recent first).
        
        Returns:
            List of trips
        """
        return self.display()
