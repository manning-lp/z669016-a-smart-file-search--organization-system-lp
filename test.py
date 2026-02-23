import os
import time
from search.linear_search import linear_search
from search.binary_search import binary_search
from sort.selection_sort import selection_sort
from sort.optimized_sort import optimized_sort

from typing import List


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
    FileRecord("file2.jpg", 2000, "2023-10-12"),
    FileRecord("file3.pdf", 500, "2023-10-15"),
    FileRecord("file4.mp3", 8000, "2023-09-01"),
    FileRecord("file5.docx", 300, "2023-11-02"),
    {"name": "FILE3.PDF", "size": 500, "date": "2023-10-15"},
    {"size": 500, "date": "2023-10-15"},
]


def load_files(root: str = "./") -> List[FileRecord]:
    if root.startswith("~"):
        root = os.path.expanduser(root)

    file_records = []
    for path in os.scandir(root):
        try:
            if not path.is_symlink() and path.is_file():
                struct_time = time.localtime(path.stat().st_mtime)
                file_records.append(FileRecord(path.name, path.stat().st_size, time.strftime("%Y-%m-%d", struct_time)))
            elif not path.is_symlink() and path.is_dir():
                file_records.extend(load_files(path.path))
        except PermissionError:
            pass
    return file_records


# Test Linear Search
def test_linear_search():
    print("\n--- Linear Search Test ---")
    start_time = time.time()
    result = linear_search(file_records, "name", "file3.pdf")
    end_time = time.time()
    print("Linear Search Result:", result)
    print(f"Execution Time: {end_time - start_time:.6f} seconds")

    # records = load_files("~/Library/CloudStorage/OneDrive-Personal/Books")
    # start_time = time.time()
    # result = linear_search(records, "name", ".pdf", normalize=str.lower, comparator=lambda a, b: b in a)
    # end_time = time.time()
    # print("Linear Search Result:", result)
    # print(f"Execution Time: {end_time - start_time:.6f} seconds")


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


if __name__ == "__main__":
    test_linear_search()
    # test_binary_search()
    # test_selection_sort()
    # test_optimized_sort()
