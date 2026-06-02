class SearchingAlgorithms:
    """
    Collection of searching algorithms implementation.
    """
    
    @staticmethod
    def linear_search(arr, target, key=None):
        """
        Linear Search Algorithm.
        Time Complexity: O(n)
        Space Complexity: O(1)
        
        Searches through the list sequentially until target is found.
        
        Args:
            arr: List to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        for i in range(len(arr)):
            current = key(arr[i]) if key else arr[i]
            if current == target:
                return i
        return -1
    
    @staticmethod
    def linear_search_all(arr, target, key=None):
        """
        Linear Search that returns all occurrences.
        
        Args:
            arr: List to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            List of all indices where target is found
        """
        results = []
        for i in range(len(arr)):
            current = key(arr[i]) if key else arr[i]
            if current == target:
                results.append(i)
        return results
    
    @staticmethod
    def binary_search(arr, target, key=None):
        """
        Binary Search Algorithm.
        Time Complexity: O(log n)
        Space Complexity: O(1)
        
        Works on sorted arrays. Divides search space in half each iteration.
        
        Args:
            arr: Sorted list to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        left = 0
        right = len(arr) - 1
        
        while left <= right:
            mid = left + (right - left) // 2
            mid_val = key(arr[mid]) if key else arr[mid]
            
            if mid_val == target:
                return mid
            elif mid_val < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1
    
    @staticmethod
    def binary_search_recursive(arr, target, left, right, key=None):
        """
        Binary Search (Recursive implementation).
        
        Args:
            arr: Sorted list to search in
            target: Value to search for
            left: Left boundary
            right: Right boundary
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        if left > right:
            return -1
        
        mid = left + (right - left) // 2
        mid_val = key(arr[mid]) if key else arr[mid]
        
        if mid_val == target:
            return mid
        elif mid_val < target:
            return SearchingAlgorithms.binary_search_recursive(
                arr, target, mid + 1, right, key
            )
        else:
            return SearchingAlgorithms.binary_search_recursive(
                arr, target, left, mid - 1, key
            )
    
    @staticmethod
    def interpolation_search(arr, target, key=None):
        """
        Interpolation Search Algorithm.
        Time Complexity: O(log log n) best case, O(n) worst case
        Space Complexity: O(1)
        
        Works well with uniformly distributed sorted data.
        
        Args:
            arr: Sorted list to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        left = 0
        right = len(arr) - 1
        
        while left <= right:
            left_val = key(arr[left]) if key else arr[left]
            right_val = key(arr[right]) if key else arr[right]
            
            # Calculate position
            if left_val == right_val:
                if left_val == target:
                    return left
                return -1
            
            pos = left + int(
                ((target - left_val) / (right_val - left_val)) * 
                (right - left)
            )
            
            # Ensure position is within bounds
            pos = max(left, min(pos, right))
            
            pos_val = key(arr[pos]) if key else arr[pos]
            
            if pos_val == target:
                return pos
            elif pos_val < target:
                left = pos + 1
            else:
                right = pos - 1
        
        return -1
    
    @staticmethod
    def jump_search(arr, target, key=None):
        """
        Jump Search Algorithm.
        Time Complexity: O(√n)
        Space Complexity: O(1)
        
        Jumps ahead by fixed intervals then performs linear search.
        
        Args:
            arr: Sorted list to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        n = len(arr)
        step = int(n ** 0.5)  # √n
        prev = 0
        
        # Find the block where target may exist
        while prev < n:
            curr_val = key(arr[min(step, n) - 1]) if key else arr[min(step, n) - 1]
            
            if curr_val < target:
                prev = step
                step += int(n ** 0.5)
                if prev >= n:
                    return -1
            else:
                break
        
        # Linear search in the block
        while prev < min(step, n):
            curr_val = key(arr[prev]) if key else arr[prev]
            
            if curr_val == target:
                return prev
            prev += 1
        
        return -1
    
    @staticmethod
    def exponential_search(arr, target, key=None):
        """
        Exponential Search Algorithm.
        Time Complexity: O(log n)
        Space Complexity: O(log n) for recursion
        
        Good for unbounded or very large arrays.
        
        Args:
            arr: Sorted list to search in
            target: Value to search for
            key: Function to extract comparison key (optional)
            
        Returns:
            Index of target if found, -1 otherwise
        """
        if len(arr) == 0:
            return -1
        
        # Find range for binary search
        i = 1
        while i < len(arr):
            curr_val = key(arr[i]) if key else arr[i]
            if curr_val >= target:
                break
            i *= 2
        
        # Binary search in the identified range
        left = i // 2
        right = min(i, len(arr) - 1)
        
        return SearchingAlgorithms.binary_search_recursive(
            arr, target, left, right, key
        )
