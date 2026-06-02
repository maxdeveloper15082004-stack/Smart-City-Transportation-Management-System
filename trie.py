class TrieNode:
    """
    Represents a single node in a Trie.
    """
    
    def __init__(self):
        """Initialize a trie node"""
        self.children = {}
        self.is_end_of_word = False
        self.data = None  # Store associated data (e.g., city info)


class Trie:
    """
    Trie (Prefix Tree) implementation.
    Used for city name autocomplete and search suggestions.
    """
    
    def __init__(self):
        """Initialize an empty trie"""
        self.root = TrieNode()
    
    def insert(self, word, data=None):
        """
        Insert a word into the trie.
        
        Args:
            word: The word to insert
            data: Associated data with the word
        """
        node = self.root
        
        for char in word:
            # Create a new node if the character doesn't exist
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        
        node.is_end_of_word = True
        node.data = data
    
    def search(self, word):
        """
        Search for an exact word in the trie.
        
        Args:
            word: The word to search
            
        Returns:
            True if found, False otherwise
        """
        node = self._find_node(word)
        return node is not None and node.is_end_of_word
    
    def search_prefix(self, prefix):
        """
        Search for all words with a given prefix.
        
        Args:
            prefix: The prefix to search
            
        Returns:
            List of words matching the prefix
        """
        node = self._find_node(prefix)
        if node is None:
            return []
        
        results = []
        self._dfs_collect_words(node, prefix, results)
        return results
    
    def autocomplete(self, prefix):
        """
        Get autocomplete suggestions for a given prefix.
        
        Args:
            prefix: The prefix to autocomplete
            
        Returns:
            List of suggestions
        """
        return self.search_prefix(prefix)
    
    def _find_node(self, prefix):
        """
        Find the node corresponding to a prefix.
        
        Args:
            prefix: The prefix to find
            
        Returns:
            The node if found, None otherwise
        """
        node = self.root
        
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        
        return node
    
    def _dfs_collect_words(self, node, prefix, results):
        """
        DFS to collect all words under a node.
        
        Args:
            node: The current node
            prefix: The prefix collected so far
            results: List to store results
        """
        if node.is_end_of_word:
            results.append((prefix, node.data))
        
        for char, child_node in node.children.items():
            self._dfs_collect_words(child_node, prefix + char, results)
    
    def delete(self, word):
        """
        Delete a word from the trie.
        
        Args:
            word: The word to delete
            
        Returns:
            True if deleted, False if not found
        """
        def _delete_helper(node, word, index):
            """Helper function for recursive deletion"""
            if index == len(word):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                node.data = None
                return len(node.children) == 0
            
            char = word[index]
            if char not in node.children:
                return False
            
            child_node = node.children[char]
            should_delete_child = _delete_helper(child_node, word, index + 1)
            
            if should_delete_child:
                del node.children[char]
                return len(node.children) == 0 and not node.is_end_of_word
            
            return False
        
        return _delete_helper(self.root, word, 0)
    
    def display_all(self):
        """
        Display all words in the trie.
        
        Returns:
            List of all words with their data
        """
        results = []
        self._dfs_collect_all(self.root, "", results)
        return results
    
    def _dfs_collect_all(self, node, prefix, results):
        """
        DFS to collect all words in the trie.
        
        Args:
            node: The current node
            prefix: The prefix collected so far
            results: List to store results
        """
        if node.is_end_of_word:
            results.append((prefix, node.data))
        
        for char, child_node in node.children.items():
            self._dfs_collect_all(child_node, prefix + char, results)
    
    def is_empty(self):
        """
        Check if the trie is empty.
        
        Returns:
            True if empty, False otherwise
        """
        return len(self.root.children) == 0


class CityAutoComplete(Trie):
    """
    Trie subclass for city name autocomplete.
    Provides intelligent city search suggestions.
    """
    
    def __init__(self):
        """Initialize city autocomplete trie"""
        super().__init__()
    
    def add_city(self, city_name, city_data):
        """
        Add a city to the autocomplete system.
        
        Args:
            city_name: Name of the city (case-insensitive)
            city_data: City information
        """
        self.insert(city_name.lower(), city_data)
    
    def find_city(self, city_name):
        """
        Find a city by exact name.
        
        Args:
            city_name: Name of the city
            
        Returns:
            City data if found, None otherwise
        """
        node = self._find_node(city_name.lower())
        if node and node.is_end_of_word:
            return node.data
        return None
    
    def get_suggestions(self, prefix):
        """
        Get city suggestions based on prefix.
        
        Args:
            prefix: The prefix to search
            
        Returns:
            List of matching city names and their data
        """
        return self.search_prefix(prefix.lower())
    
    def remove_city(self, city_name):
        """
        Remove a city from the autocomplete system.
        
        Args:
            city_name: Name of the city
            
        Returns:
            True if removed, False if not found
        """
        return self.delete(city_name.lower())
    
    def get_all_cities(self):
        """
        Get all cities in the system.
        
        Returns:
            List of all cities with their data
        """
        return self.display_all()
