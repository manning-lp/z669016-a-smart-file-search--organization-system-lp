"""
quick_sort.py

In this module, we will implement the Quick Sort algorithm.

Theory and Explanation:
-----------------------
1. Quick Sort is a divide-and-conquer algorithm. It works by selecting a 'pivot' 
   element from the array and partitioning the other elements into two sub-arrays, 
   according to whether they are less than or greater than the pivot.
2. The sub-arrays are then sorted recursively.
3. Time Complexity: 
   - Average Case: O(n log n)
   - Worst Case: O(n^2) (e.g., when the pivot is always the smallest or largest element)
4. Space Complexity: O(log n) due to the recursion stack.
"""

from search.binary_search import _value_of


def quick_sort(file_records, attribute):
    """
    Recursive Quick Sort implementation.
    
    This implementation uses the last element as the pivot.
    For simplicity and to keep it functional (not in-place for easier understanding),
    it creates new lists for each partition.
    """
    if len(file_records) <= 1:
        return file_records

    # Selecting the pivot (using the last element)
    pivot_record = file_records[-1]
    pivot_value = _value_of(pivot_record, attribute)

    left = []
    middle = []
    right = []

    for record in file_records:
        val = _value_of(record, attribute)
        if val < pivot_value:
            left.append(record)
        elif val == pivot_value:
            middle.append(record)
        else:
            right.append(record)

    # Recursively sort the left and right partitions and combine
    return quick_sort(left, attribute) + middle + quick_sort(right, attribute)
