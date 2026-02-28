import time
from typing import Any

from search.linear_search import linear_search
from search.binary_search import binary_search
from sort.selection_sort import selection_sort
from sort.merge_sort import merge_sort
from sort.quick_sort import quick_sort
from sort.bubble_sort import bubble_sort
from sort.optimized_sort import optimized_sort
from utils.file_manager import FileManager


class FileRecord:
    """Class representing a file with attributes for testing purposes."""

    def __init__(self, name, size, date):
        self.name = name
        self.size = size
        self.date = date

    def __repr__(self):
        return f"FileRecord(name='{self.name}', size={self.size}, date='{self.date}')"


# Sample Dataset
file_records = [
    FileRecord("file1.txt", 150, "2023-11-01"),
    FileRecord("file3.pdf", 1, "2023-10-15"),
    FileRecord("file2.jpg", 2000, "2023-10-12"),
    FileRecord("file3.pdf", 2, "2023-10-15"),
    FileRecord("file4.mp3", 8000, "2023-09-01"),
    {"name": "file3.pdf", "size": 3, "date": "2023-10-15"},
    FileRecord("file5.docx", 300, "2023-11-02")
]


# Test Linear Search
def test_linear_search():
    print("\n--- Linear Search Test ---")
    start_time = time.time()
    result = linear_search(file_records, "name", "file3.pdf")
    end_time = time.time()
    print("Linear Search Result:", result)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


# Binary Search test that runs wrapper, iterative, and recursive (if available)
def test_binary_search():
    print("\n--- Binary Search Test (wrapper + iterative + recursive) ---")

    # 1) Prepare sorted data once (Timsort via optimized_sort)
    sorted_records = optimized_sort(file_records, "name")
    target = "file3.pdf"

    # 2) Collect available implementations
    impls = [("wrapper", binary_search)]
    try:
        # These may or may not exist in your binary_search module
        from search.binary_search import binary_search_iterative, binary_search_recursive
        impls.append(("iterative", binary_search_iterative))
        impls.append(("recursive", binary_search_recursive))
    except Exception:
        pass  # wrapper-only is fine

    # 3) Run each implementation, time it, and print concise results
    for label, fn in impls:
        start = time.time()
        result = fn(sorted_records, "name", target)
        elapsed = time.time() - start

        # Show just the names for readability
        names = [(r["name"] if isinstance(r, dict) else r.name) for r in result]
        print(f"{label.capitalize():>10}: matches={len(result)} -> {names} | {elapsed:.6f}s")


# Test Selection Sort
def test_selection_sort():
    print("\n--- Selection Sort Test ---")
    unsorted_records = file_records.copy()
    start_time = time.time()
    sorted_records = selection_sort([], "size")
    sorted_records = selection_sort(unsorted_records, "size")
    end_time = time.time()
    print("Selection Sort Result:", sorted_records)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


# Test Optimized Sort (Timsort)
def test_optimized_sort():
    print("\n--- Optimized Sort Test ---")
    unsorted_records = file_records.copy()
    start_time = time.time()
    sorted_records = optimized_sort(unsorted_records, "size")
    end_time = time.time()
    print("Optimized Sort Result:", sorted_records)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


# Test Merge Sort
def test_merge_sort():
    print("\n--- Merge Sort Test ---")
    unsorted_records = file_records.copy()
    start_time = time.time()
    sorted_records = merge_sort(unsorted_records, "size")
    end_time = time.time()
    print("Merge Sort Result:", sorted_records)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


# Test Quick Sort
def test_quick_sort():
    print("\n--- Quick Sort Test ---")
    unsorted_records = file_records.copy()
    start_time = time.time()
    sorted_records = quick_sort(unsorted_records, "size")
    end_time = time.time()
    print("Quick Sort Result:", sorted_records)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


# Test Bubble Sort
def test_bubble_sort():
    print("\n--- Bubble Sort Test ---")
    unsorted_records = file_records.copy()
    start_time = time.time()
    sorted_records = bubble_sort(unsorted_records, "size")
    end_time = time.time()
    print("Bubble Sort Result:", sorted_records)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")


def test_sort_compare_unsorted():
    files = []
    for _ in range(1000):
        files.extend(file_records)
    print("Compare an unsorted list of {len(files)} files:")
    compare_sort(files)


def test_sort_compare_sorted():
    files = []
    for _ in range(1000):
        files.extend(file_records)
    files = optimized_sort(files, "name")

    print("Compare a sorted list of {len(files)} files:")
    compare_sort(files)


def compare_sort(files: list[Any]):
    fm = FileManager(files.copy())
    start_time = time.time()
    fm.optimized_sort("name")
    end_time = time.time()
    print(f"Optimized Sort Time: {end_time - start_time:.6f} seconds")

    fm = FileManager(files.copy())
    start_time = time.time()
    fm.selection_sort("name")
    end_time = time.time()
    print(f"Selection Sort Time: {end_time - start_time:.6f} seconds")

    fm = FileManager(files.copy())
    start_time = time.time()
    fm.bubble_sort("name")
    end_time = time.time()
    print(f"Bubble Sort Time: {end_time - start_time:.6f} seconds")

    fm = FileManager(files.copy())
    start_time = time.time()
    fm.merge_sort("name")
    end_time = time.time()
    print(f"Merge Sort Time: {end_time - start_time:.6f} seconds")

    fm = FileManager(files.copy())
    start_time = time.time()
    fm.quick_sort("name")
    end_time = time.time()
    print(f"Quick Sort Time: {end_time - start_time:.6f} seconds")


if __name__ == "__main__":
    test_linear_search()
    test_binary_search()
    test_selection_sort()
    test_merge_sort()
    test_quick_sort()
    test_bubble_sort()
    test_optimized_sort()
    test_sort_compare_unsorted()
    test_sort_compare_sorted()
