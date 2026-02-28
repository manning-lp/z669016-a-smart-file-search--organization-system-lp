"""
bubble_sort.py

In this module, we will implement the Bubble Sort algorithm.

Theory and Explanation:
-----------------------
1. Bubble Sort is a simple comparison-based sorting algorithm. 
2. It repeatedly steps through the list, compares adjacent elements and swaps 
   them if they are in the wrong order. 
3. The pass through the list is repeated until the list is sorted.
4. Time Complexity: 
   - Average and Worst Case: O(n^2)
   - Best Case: O(n) (if the list is already sorted, with optimization)
5. Space Complexity: O(1) as it is an in-place sorting algorithm.
"""

from search.binary_search import _value_of


def bubble_sort(file_records, attribute):
    """
    In-place Bubble Sort implementation.
    
    Optimized with a 'swapped' flag to terminate early if the list is already sorted.
    """
    n = len(file_records)
    if n <= 1:
        return file_records

    for i in range(n):
        swapped = False
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Compare adjacent elements
            if _value_of(file_records[j], attribute) > _value_of(file_records[j + 1], attribute):
                # Swap if they are in the wrong order
                file_records[j], file_records[j + 1] = file_records[j + 1], file_records[j]
                swapped = True

        # If no two elements were swapped by inner loop, then break
        if not swapped:
            break

    return file_records
