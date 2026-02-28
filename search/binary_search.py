"""
binary_search.py

AFTER VERSION (Solution with Extensive Documentation)
-----------------------------------------------------
This module provides a **well-documented** implementation of Binary Search with
*both* the **iterative** and the **recursive** approaches, plus careful handling
of common pitfalls and duplicates.

What this file contains
-----------------------
1) `binary_search(...)` — a convenience wrapper (defaults to the iterative version).
2) `binary_search_iterative(...)` — loop-based implementation.
3) `binary_search_recursive(...)` — recursion-based implementation.
4) `_value_of(record, attribute)` — a small helper to read attributes from
   either **objects** or **dicts** safely.
5) Abundant comments explaining **why** each step is done and how to adapt it.

Core idea recap
---------------
- **Binary Search** requires **sorted data** by the same `attribute` you will search on.
- It repeatedly inspects the **middle** of the current range and discards half of the
  range each step, achieving **O(log n)** search time (not counting any duplicate
  collection work).
- To **return all matches** (i.e., duplicates), we first find **one** match, then
  expand **left and right** to collect neighbors equal to the target.

When to use which approach?
---------------------------
- **Iterative** (loop-based): preferred in production; no recursion overhead; explicit control.
- **Recursive**: elegant and expressive; good for learning and interviews; avoid for very
  large inputs in languages with small recursion limits.

Preconditions & assumptions
---------------------------
- `file_records` is **sorted by `attribute` in ascending order**. If this is not true,
  results are **undefined** (likely empty/wrong).
- `attribute` must exist on each record (object attribute or dict key) *for proper sorting*.
  If some records don’t have it, their position/order is undefined. We still handle
  missing attributes defensively *during search*, but your dataset should be clean.

Handling objects vs dicts
-------------------------
- This solution supports both:
  - **Objects** with attributes, e.g., `record.name`.
  - **Dicts** with keys, e.g., `record["name"]`.
- The `_value_of(record, attribute)` helper abstracts that away.

Duplicates collection strategy
------------------------------
- Once a match at index `mid` is found:
  - Scan **left** (`i = mid - 1, mid - 2, ...`) while values equal target.
  - Scan **right** (`j = mid + 1, mid + 2, ...`) while values equal target.
- To preserve **sorted order** in the returned list:
  - Collect left-side matches in a temporary list, then **reverse** it
    before concatenation: `results = left_matches_reversed + [mid] + right_matches`.

Example usage
-------------
>>> # Suppose records sorted by 'size'
>>> results = binary_search(file_records, attribute="size", value=2000)
>>> # Or explicit method:
>>> results = binary_search_iterative(file_records, "name", "report.docx")
>>> results = binary_search_recursive(file_records, "name", "report.docx")

Edge cases
----------
- Target not present → return `[]`.
- Empty list → return `[]`.
- All elements equal to target → return all.
- Mixed objects/dicts → still works as long as sorting was performed coherently.

"""

from typing import Any, List, Sequence


# ---------------------------------------------------------------------------
# Helper: read attribute value from either an object or a dict.
# Centralizing this logic keeps the search functions clean and consistent.
# ---------------------------------------------------------------------------
def _value_of(record: Any, attribute: str) -> Any:
    """
    Return `record[attribute]` if `record` is a dict, else `getattr(record, attribute)`.

    Notes:
    - We do not supply a default on getattr here: if the attribute is truly missing,
      Python will raise AttributeError, which signals a data-quality or sorting issue.
    - If you want "soft" behavior, you could replace this with getattr(record, attribute, None),
      but then `None` could be ambiguous if it's a valid stored value.
    """
    if isinstance(record, dict):
        # KeyError here indicates the dataset is inconsistent with the "sorted by attribute" assumption.
        return record[attribute]
    # AttributeError here indicates the dataset is inconsistent with the "sorted by attribute" assumption.
    return getattr(record, attribute)


# ---------------------------------------------------------------------------
# Public wrapper: defaults to the iterative approach.
# ---------------------------------------------------------------------------
def binary_search(file_records: Sequence[Any], attribute: str, value: Any) -> List[Any]:
    """
    Convenience wrapper that calls the **iterative** implementation by default.

    Parameters
    ----------
    file_records : Sequence[Any]
        A sequence (e.g., list/tuple) of records **sorted by `attribute`** in ascending order.
        Each record is either a dict (with key `attribute`) or an object (with attribute `attribute`).
    attribute : str
        The attribute/key used for sorting and comparison.
    value : Any
        The target value to search for.

    Returns
    -------
    List[Any]
        All matching records. Empty list if no matches.

    See also
    --------
    - `binary_search_iterative(...)`
    - `binary_search_recursive(...)`
    """
    return binary_search_iterative(file_records, attribute, value)


# ---------------------------------------------------------------------------
# Iterative implementation
# ---------------------------------------------------------------------------
def binary_search_iterative(file_records: Sequence[Any], attribute: str, value: Any) -> List[Any]:
    """
    Iterative (loop-based) Binary Search that returns **all** records whose `attribute` equals `value`.

    Algorithm (high level)
    ----------------------
    1) Maintain two pointers: `left = 0`, `right = len(file_records) - 1`.
    2) While `left <= right`:
       - Compute `mid`.
       - Compare `file_records[mid].[attribute]` to `value`:
         * If equal: collect this element + all left/right duplicates, then **stop**.
         * If less : search in the right half (`left = mid + 1`).
         * If greater: search in the left half (`right = mid - 1`).
    3) If no equal element is found, return `[]`.

    Complexity
    ----------
    - Search portion: O(log n)
    - Duplicate collection: O(k) where k = number of neighbors equal to `value`
    - Total: O(log n + k)

    Parameters
    ----------
    file_records : Sequence[Any]
        Sorted sequence of records (by `attribute`).
    attribute : str
        Attribute/key used for ordering and comparison.
    value : Any
        Target value.

    Returns
    -------
    List[Any]
        All matching records in **sorted order**.
    """
    results: List[Any] = []
    left = 0
    right = len(file_records) - 1

    # Standard loop-based binary search for one matching index.
    while left <= right:
        # In Python, (left + right) // 2 is safe from overflow, but in other languages,
        # prefer left + (right - left) // 2 to avoid integer overflow.
        mid = (left + right) // 2
        mid_val = _value_of(file_records[mid], attribute)

        if mid_val == value:
            # Found one match at `mid`.
            # Now expand left and right to collect ALL duplicates.

            # Left sweep (collect in a temp list to preserve final order)
            left_matches: List[Any] = []
            i = mid - 1
            while i >= 0 and _value_of(file_records[i], attribute) == value:
                left_matches.append(file_records[i])
                i -= 1
            left_matches.reverse()  # so that overall order remains ascending

            # Right sweep
            right_matches: List[Any] = []
            j = mid + 1
            while j < len(file_records) and _value_of(file_records[j], attribute) == value:
                right_matches.append(file_records[j])
                j += 1

            # Combine in sorted order: left block + mid + right block
            results.extend(left_matches)
            results.append(file_records[mid])
            results.extend(right_matches)

            # We can break because we've collected all contiguous equals around `mid`.
            break

        elif mid_val < value:
            # Target lies to the right half
            left = mid + 1
        else:
            # Target lies to the left half
            right = mid - 1

    # If no match was found, results will be empty
    return results


# ---------------------------------------------------------------------------
# Recursive implementation
# ---------------------------------------------------------------------------
def binary_search_recursive(
    file_records: Sequence[Any],
    attribute: str,
    value: Any,
    left: int = 0,
    right: int | None = None,
) -> List[Any]:
    """
    Recursive Binary Search that returns **all** records whose `attribute` equals `value`.

    Design
    ------
    - The recursive function narrows the range [`left`, `right`] until:
      * Base case (left > right): no match → return [].
      * Mid equals value: collect duplicates around mid and return the combined list.
      * Mid < value : recurse into the right half.
      * Mid > value : recurse into the left half.

    Tailoring & limitations
    -----------------------
    - Python has a recursion limit (often ~1000). For very large inputs, prefer the iterative version.
    - Logic for duplicates is identical to the iterative version once a match is found.

    Parameters
    ----------
    file_records : Sequence[Any]
        Sorted sequence of records (by `attribute`).
    attribute : str
        Attribute/key used for ordering and comparison.
    value : Any
        Target value to search for.
    left : int, optional
        Left boundary of the current search range (inclusive).
    right : int | None, optional
        Right boundary of the current search range (inclusive). If None, set to len(...)-1.

    Returns
    -------
    List[Any]
        All matching records in **sorted order**.
    """
    if right is None:
        right = len(file_records) - 1

    # Base case: empty interval → no match
    if left > right:
        return []

    mid = (left + right) // 2
    mid_val = _value_of(file_records[mid], attribute)

    if mid_val == value:
        # Found a match at mid → collect neighbors
        left_matches: List[Any] = []
        i = mid - 1
        while i >= 0 and _value_of(file_records[i], attribute) == value:
            left_matches.append(file_records[i])
            i -= 1
        left_matches.reverse()

        right_matches: List[Any] = []
        j = mid + 1
        while j < len(file_records) and _value_of(file_records[j], attribute) == value:
            right_matches.append(file_records[j])
            j += 1

        return [*left_matches, file_records[mid], *right_matches]

    elif mid_val < value:
        # Recurse into the right half
        return binary_search_recursive(file_records, attribute, value, mid + 1, right)
    else:
        # Recurse into the left half
        return binary_search_recursive(file_records, attribute, value, left, mid - 1)
