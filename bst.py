class BSTNode:
    """
    Represents a single node in a Binary Search Tree.
    """
    
    def __init__(self, data, key=None):
        """
        Initialize a BST node.
        
        Args:
            data: The data to be stored
            key: The key for comparison (defaults to data)
        """
        self.data = data
        self.key = key if key is not None else data
        self.left = None
        self.right = None


class BinarySearchTree:
    """
    Binary Search Tree implementation.
    Used to store and manage vehicle records.
    """
    
    def __init__(self):
        """Initialize an empty BST"""
        self.root = None
    
    def insert(self, data, key=None):
        """
        Insert a node into the BST.
        
        Args:
            data: The data to be inserted
            key: The key for comparison
        """
        if self.root is None:
            self.root = BSTNode(data, key)
        else:
            self._insert_recursive(self.root, data, key)
    
    def _insert_recursive(self, node, data, key):
        """
        Helper method to recursively insert a node.
        
        Args:
            node: The current node
            data: The data to be inserted
            key: The key for comparison
        """
        if key < node.key:
            if node.left is None:
                node.left = BSTNode(data, key)
            else:
                self._insert_recursive(node.left, data, key)
        else:
            if node.right is None:
                node.right = BSTNode(data, key)
            else:
                self._insert_recursive(node.right, data, key)
    
    def search(self, key):
        """
        Search for a node with a specific key.
        
        Args:
            key: The key to search for
            
        Returns:
            The data if found, None otherwise
        """
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        """
        Helper method to recursively search for a node.
        
        Args:
            node: The current node
            key: The key to search for
            
        Returns:
            The data if found, None otherwise
        """
        if node is None:
            return None
        
        if key == node.key:
            return node.data
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
    
    def delete(self, key):
        """
        Delete a node with a specific key.
        
        Args:
            key: The key to delete
        """
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node, key):
        """
        Helper method to recursively delete a node.
        
        Args:
            node: The current node
            key: The key to delete
            
        Returns:
            The modified subtree
        """
        if node is None:
            return None
        
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Node to delete found
            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return None
            
            # Case 2: One child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            
            # Case 3: Two children
            # Find the in-order successor (smallest in right subtree)
            min_larger_node = self._find_min(node.right)
            node.key = min_larger_node.key
            node.data = min_larger_node.data
            node.right = self._delete_recursive(node.right, min_larger_node.key)
        
        return node
    
    def _find_min(self, node):
        """
        Find the node with minimum key in a subtree.
        
        Args:
            node: The root of the subtree
            
        Returns:
            The node with minimum key
        """
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def inorder_traversal(self):
        """
        In-order traversal of the BST (Left, Root, Right).
        
        Returns:
            List of elements in sorted order
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        """
        Helper method for in-order traversal.
        
        Args:
            node: The current node
            result: List to store the traversal result
        """
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)
    
    def preorder_traversal(self):
        """
        Pre-order traversal of the BST (Root, Left, Right).
        
        Returns:
            List of elements in pre-order
        """
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node, result):
        """
        Helper method for pre-order traversal.
        
        Args:
            node: The current node
            result: List to store the traversal result
        """
        if node is not None:
            result.append(node.data)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder_traversal(self):
        """
        Post-order traversal of the BST (Left, Right, Root).
        
        Returns:
            List of elements in post-order
        """
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node, result):
        """
        Helper method for post-order traversal.
        
        Args:
            node: The current node
            result: List to store the traversal result
        """
        if node is not None:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.data)
    
    def is_empty(self):
        """
        Check if the BST is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return self.root is None
    
    def get_height(self):
        """
        Get the height of the BST.
        
        Returns:
            Height of the tree
        """
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node):
        """
        Helper method to get height.
        
        Args:
            node: The current node
            
        Returns:
            Height of the subtree
        """
        if node is None:
            return -1
        return 1 + max(self._height_recursive(node.left), 
                       self._height_recursive(node.right))


class VehicleRecordBST(BinarySearchTree):
    """
    BST subclass for storing vehicle records.
    Vehicles are indexed by their ID for efficient lookup.
    """
    
    def __init__(self):
        """Initialize vehicle BST"""
        super().__init__()
    
    def add_vehicle(self, vehicle_id, vehicle_data):
        """
        Add a vehicle to the BST.
        
        Args:
            vehicle_id: The unique vehicle ID
            vehicle_data: The vehicle information
        """
        self.insert(vehicle_data, vehicle_id)
    
    def find_vehicle(self, vehicle_id):
        """
        Find a vehicle by its ID.
        
        Args:
            vehicle_id: The vehicle ID to search
            
        Returns:
            Vehicle data if found, None otherwise
        """
        return self.search(vehicle_id)
    
    def remove_vehicle(self, vehicle_id):
        """
        Remove a vehicle by its ID.
        
        Args:
            vehicle_id: The vehicle ID to delete
        """
        self.delete(vehicle_id)
    
    def get_all_vehicles_sorted(self):
        """
        Get all vehicles in sorted order by ID.
        
        Returns:
            List of vehicles sorted by ID
        """
        return self.inorder_traversal()
