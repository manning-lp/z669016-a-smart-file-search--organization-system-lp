"""
selection_sort.py

In this module, we will implement the Selection Sort algorithm.

Theory and Explanation:
-----------------------
1. Selection Sort is a simple sorting algorithm.
2. It finds the minimum element in the unsorted part of the list 
   and swaps it with the element at the beginning of that part.
3. Time Complexity: O(n^2).
"""

from search.binary_search import _value_of


def selection_sort(file_records, attribute):
    if not file_records:
        return file_records

    for i in range(len(file_records)):
        min_index = i
        for j in range(i + 1, len(file_records)):
            if _value_of(file_records[j], attribute) < _value_of(file_records[min_index], attribute):
                min_index = j

        file_records[i], file_records[min_index] = file_records[min_index], file_records[i]

    return file_records
