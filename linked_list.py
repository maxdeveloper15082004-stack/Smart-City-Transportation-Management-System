class Node:
    """
    Represents a single node in a linked list.
    """
    
    def __init__(self, data):
        """
        Initialize a node.
        
        Args:
            data: The data to be stored in the node
        """
        self.data = data
        self.next = None


class LinkedList:
    """
    Singly Linked List implementation.
    Used to store route history in the transportation system.
    """
    
    def __init__(self):
        """Initialize an empty linked list"""
        self.head = None
    
    def insert_at_beginning(self, data):
        """
        Insert a node at the beginning of the list.
        
        Args:
            data: The data to be inserted
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def insert_at_end(self, data):
        """
        Insert a node at the end of the list.
        
        Args:
            data: The data to be inserted
        """
        new_node = Node(data)
        
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def insert_at_position(self, data, position):
        """
        Insert a node at a specific position.
        
        Args:
            data: The data to be inserted
            position: The position (0-indexed)
        """
        if position == 0:
            self.insert_at_beginning(data)
            return
        
        new_node = Node(data)
        current = self.head
        for i in range(position - 1):
            if current is None:
                return False
            current = current.next
        
        if current is None:
            return False
        
        new_node.next = current.next
        current.next = new_node
    
    def delete_at_beginning(self):
        """Delete the first node from the list"""
        if self.head:
            self.head = self.head.next
    
    def delete_at_end(self):
        """Delete the last node from the list"""
        if not self.head:
            return
        
        if not self.head.next:
            self.head = None
            return
        
        current = self.head
        while current.next.next:
            current = current.next
        current.next = None
    
    def delete_by_value(self, data):
        """
        Delete a node with a specific value.
        
        Args:
            data: The data to be deleted
        """
        if not self.head:
            return
        
        if self.head.data == data:
            self.head = self.head.next
            return
        
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next
    
    def search(self, data):
        """
        Search for a node with specific data.
        
        Args:
            data: The data to search for
            
        Returns:
            True if found, False otherwise
        """
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def traverse(self):
        """
        Traverse and return all elements in the list.
        
        Returns:
            List of all elements
        """
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    
    def is_empty(self):
        """
        Check if the list is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return self.head is None
    
    def get_length(self):
        """
        Get the length of the list.
        
        Returns:
            Number of nodes in the list
        """
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
    
    def reverse(self):
        """Reverse the linked list"""
        prev = None
        current = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        self.head = prev
    
    def display(self):
        """
        Display the linked list as a string.
        
        Returns:
            String representation of the list
        """
        elements = self.traverse()
        if not elements:
            return "Empty List"
        return " -> ".join(str(e) for e in elements)


class RouteHistory(LinkedList):
    """
    Linked List subclass for storing route history.
    Each route record contains journey details.
    """
    
    def __init__(self):
        """Initialize route history"""
        super().__init__()
    
    def add_route(self, route_info):
        """
        Add a route to the history.
        
        Args:
            route_info (dict): Dictionary containing route details
        """
        self.insert_at_end(route_info)
    
    def remove_route(self, route_id):
        """
        Remove a route by its ID.
        
        Args:
            route_id: The ID of the route to remove
        """
        # Create a comparable object for deletion
        current = self.head
        while current:
            if isinstance(current.data, dict) and current.data.get('route_id') == route_id:
                self.delete_by_value(current.data)
                return True
            current = current.next
        return False
    
    def get_all_routes(self):
        """
        Get all routes in the history.
        
        Returns:
            List of all routes
        """
        return self.traverse()
