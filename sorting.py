class SortingAlgorithms:
    """
    Collection of sorting algorithms implementation.
    """
    
    @staticmethod
    def bubble_sort(arr, key=None, reverse=False):
        """
        Bubble Sort Algorithm.
        Time Complexity: O(n²) worst case, O(n) best case
        Space Complexity: O(1)
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        n = len(arr)
        arr = arr.copy()
        
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                # Determine comparison
                val1 = key(arr[j]) if key else arr[j]
                val2 = key(arr[j + 1]) if key else arr[j + 1]
                
                condition = val1 > val2 if not reverse else val1 < val2
                
                if condition:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            
            if not swapped:
                break
        
        return arr
    
    @staticmethod
    def selection_sort(arr, key=None, reverse=False):
        """
        Selection Sort Algorithm.
        Time Complexity: O(n²)
        Space Complexity: O(1)
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        n = len(arr)
        arr = arr.copy()
        
        for i in range(n):
            # Find the index of minimum (or maximum if reverse) element
            min_idx = i
            for j in range(i + 1, n):
                val_min = key(arr[min_idx]) if key else arr[min_idx]
                val_j = key(arr[j]) if key else arr[j]
                
                condition = val_j < val_min if not reverse else val_j > val_min
                
                if condition:
                    min_idx = j
            
            # Swap
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
        
        return arr
    
    @staticmethod
    def insertion_sort(arr, key=None, reverse=False):
        """
        Insertion Sort Algorithm.
        Time Complexity: O(n²) worst case, O(n) best case
        Space Complexity: O(1)
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        n = len(arr)
        arr = arr.copy()
        
        for i in range(1, n):
            key_item = arr[i]
            key_value = key(key_item) if key else key_item
            j = i - 1
            
            while j >= 0:
                val_j = key(arr[j]) if key else arr[j]
                
                condition = val_j > key_value if not reverse else val_j < key_value
                
                if condition:
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            
            arr[j + 1] = key_item
        
        return arr
    
    @staticmethod
    def merge_sort(arr, key=None, reverse=False):
        """
        Merge Sort Algorithm.
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        if len(arr) <= 1:
            return arr.copy()
        
        def merge(left, right):
            """Merge two sorted lists"""
            result = []
            i = j = 0
            
            while i < len(left) and j < len(right):
                left_val = key(left[i]) if key else left[i]
                right_val = key(right[j]) if key else right[j]
                
                condition = left_val <= right_val if not reverse else left_val >= right_val
                
                if condition:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            
            result.extend(left[i:])
            result.extend(right[j:])
            return result
        
        # Divide
        mid = len(arr) // 2
        left = SortingAlgorithms.merge_sort(arr[:mid], key, reverse)
        right = SortingAlgorithms.merge_sort(arr[mid:], key, reverse)
        
        # Conquer
        return merge(left, right)
    
    @staticmethod
    def quick_sort(arr, key=None, reverse=False):
        """
        Quick Sort Algorithm.
        Time Complexity: O(n log n) average, O(n²) worst case
        Space Complexity: O(log n) recursive stack
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        if len(arr) <= 1:
            return arr.copy()
        
        def partition(low, high):
            """Partition array around pivot"""
            pivot = arr[high]
            pivot_val = key(pivot) if key else pivot
            i = low - 1
            
            for j in range(low, high):
                val_j = key(arr[j]) if key else arr[j]
                
                condition = val_j < pivot_val if not reverse else val_j > pivot_val
                
                if condition:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            return i + 1
        
        def quick_sort_helper(low, high):
            """Recursive quicksort"""
            if low < high:
                pi = partition(low, high)
                quick_sort_helper(low, pi - 1)
                quick_sort_helper(pi + 1, high)
        
        arr = arr.copy()
        quick_sort_helper(0, len(arr) - 1)
        return arr
    
    @staticmethod
    def heap_sort(arr, key=None, reverse=False):
        """
        Heap Sort Algorithm.
        Time Complexity: O(n log n)
        Space Complexity: O(1)
        
        Args:
            arr: List to sort
            key: Function to extract comparison key (optional)
            reverse: Sort in descending order if True
            
        Returns:
            Sorted list
        """
        arr = arr.copy()
        
        def heapify(n, i):
            """Maintain heap property"""
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            if left < n:
                left_val = key(arr[left]) if key else arr[left]
                largest_val = key(arr[largest]) if key else arr[largest]
                
                condition = left_val > largest_val if not reverse else left_val < largest_val
                
                if condition:
                    largest = left
            
            if right < n:
                right_val = key(arr[right]) if key else arr[right]
                largest_val = key(arr[largest]) if key else arr[largest]
                
                condition = right_val > largest_val if not reverse else right_val < largest_val
                
                if condition:
                    largest = right
            
            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(n, largest)
        
        n = len(arr)
        
        # Build heap
        for i in range(n // 2 - 1, -1, -1):
            heapify(n, i)
        
        # Extract elements from heap
        for i in range(n - 1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]
            heapify(i, 0)
        
        return arr
