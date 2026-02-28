"""
binary_search.py

Preconditions (must read)
-------------------------
- Input **must be sorted** by the *same* `attribute` you will search on.
- The `attribute` should exist consistently on each record used for sorting.
- Mixed record types are allowed: dicts and objects together are OK if sorting
  and comparisons are coherent.

Core concept recap (very short)
-------------------------------
- Binary search repeatedly probes the **middle** of a sorted range and discards
  half each step until the target is found or the range is empty.
- Complexity to find one match: **O(log n)**; collecting duplicates around the
  match costs **O(k)**, where k is the number of neighbors equal to `value`.
"""

from typing import Any, List, Sequence


# ---------------------------------------------------------------------------
# Helper: read attribute value from either an object or a dict.
# ---------------------------------------------------------------------------
def _value_of(record: Any, attribute: str) -> Any:
    if isinstance(record, dict):
        if attribute in record:
            return record.get(attribute)
    else:
        if hasattr(record, attribute):
            return getattr(record, attribute, None)

    raise AttributeError(f"Missing attribute '{attribute}' in record/dict: {record!r}")


# ---------------------------------------------------------------------------
# Public wrapper: defaults to the iterative approach.
# ---------------------------------------------------------------------------
def binary_search(file_records: Sequence[Any], attribute: str, value: Any) -> List[Any]:
    return binary_search_iterative(file_records, attribute, value)


# ---------------------------------------------------------------------------
# Iterative implementation (loop-based)
# ---------------------------------------------------------------------------
def binary_search_iterative(file_records: Sequence[Any], attribute: str, value: Any) -> List[Any]:
    if not file_records:
        return []

    left, right = 0, len(file_records) - 1
    while left <= right:
        mid = (left + right) // 2
        mid_val = _value_of(file_records[mid], attribute)
        if mid_val == value:
            break

        if mid_val < value:
            left = mid + 1
        else:
            right = mid - 1

    return _result(attribute, file_records, mid, mid_val, value)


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
    if right is None:
        right = len(file_records) - 1

    if left > right:
        return []

    mid = (left + right) // 2
    mid_val = _value_of(file_records[mid], attribute)
    if mid_val < value:
        return binary_search_recursive(file_records, attribute, value, mid + 1, right)
    elif mid_val > value:
        return binary_search_recursive(file_records, attribute, value, left, mid - 1)

    return _result(attribute, file_records, mid, mid_val, value)


def _result(attribute: str, file_records: Sequence[Any], mid: int | Any, mid_val, value) -> list[Any]:
    found = []
    if mid_val == value:
        i = mid - 1
        while i >= 0 and _value_of(file_records[i], attribute) == value:
            found.append(file_records[i])
            i -= 1
        found.reverse()

        i = mid
        while i < len(file_records) and _value_of(file_records[i], attribute) == value:
            found.append(file_records[i])
            i += 1

    return found
