class Queue:
    """
    Queue implementation using a list.
    Used to manage passenger ride requests.
    """
    
    def __init__(self):
        """Initialize an empty queue"""
        self.items = []
    
    def enqueue(self, item):
        """
        Add an item to the rear of the queue.
        
        Args:
            item: The item to be added
        """
        self.items.append(item)
    
    def dequeue(self):
        """
        Remove and return the item from the front of the queue.
        
        Returns:
            The front item or None if queue is empty
        """
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """
        Get the front item without removing it.
        
        Returns:
            The front item or None if queue is empty
        """
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        """
        Check if the queue is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the size of the queue.
        
        Returns:
            Number of items in the queue
        """
        return len(self.items)
    
    def display(self):
        """
        Display all items in the queue (front to rear).
        
        Returns:
            List of items
        """
        return self.items.copy()
    
    def clear(self):
        """Clear the entire queue"""
        self.items.clear()


class PassengerRequestQueue(Queue):
    """
    Queue subclass for managing passenger ride requests.
    Processes requests in FIFO order.
    """
    
    def __init__(self):
        """Initialize passenger request queue"""
        super().__init__()
    
    def add_request(self, request_info):
        """
        Add a passenger request to the queue.
        
        Args:
            request_info (dict): Dictionary containing request details
        """
        self.enqueue(request_info)
    
    def process_request(self):
        """
        Process the next request in the queue.
        
        Returns:
            The request details or None if queue is empty
        """
        return self.dequeue()
    
    def get_next_request(self):
        """
        View the next request without processing it.
        
        Returns:
            The front request or None if queue is empty
        """
        return self.front()
    
    def view_all_requests(self):
        """
        Display all pending requests.
        
        Returns:
            List of all requests
        """
        return self.display()
    
    def request_count(self):
        """
        Get the number of pending requests.
        
        Returns:
            Number of requests in queue
        """
        return self.size()
