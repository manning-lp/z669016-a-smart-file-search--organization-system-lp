"""
merge_sort.py

In this module, we will implement the Merge Sort algorithm.

Theory and Explanation:
-----------------------
1. Merge Sort is a divide-and-conquer algorithm that divides the list into halves, 
   sorts each half, and then merges the sorted halves back together.
2. Time Complexity: O(n log n) in all cases, making it efficient for large datasets.
"""

from search.binary_search import _value_of


def merge_sort(file_records, attribute):
    """
    Recursive Merge Sort implementation.
    
    1. Divide: Split the list into two halves.
    2. Conquer: Recursively sort each half.
    3. Combine: Merge the sorted halves back into a single sorted list.
    """
    # Base case: if the list has 0 or 1 elements, it is already sorted.
    if len(file_records) <= 1:
        return file_records

    # 1. Divide: find the middle and split.
    mid = len(file_records) // 2
    left_half = file_records[:mid]
    right_half = file_records[mid:]

    # 2. Conquer: recursively sort each half.
    # Note: merge_sort returns a NEW sorted list.
    left_sorted = merge_sort(left_half, attribute)
    right_sorted = merge_sort(right_half, attribute)

    # 3. Combine: merge the sorted halves.
    return _merge(left_sorted, right_sorted, attribute)


def _merge(left, right, attribute):
    """
    Helper function to merge two sorted lists.
    """
    result = []
    i = 0
    j = 0

    # Compare elements from both lists and pick the smaller one.
    while i < len(left) and j < len(right):
        if _value_of(left[i], attribute) <= _value_of(right[j], attribute):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements from the left list.
    while i < len(left):
        result.append(left[i])
        i += 1

    # Append any remaining elements from the right list.
    while j < len(right):
        result.append(right[j])
        j += 1

    return result
