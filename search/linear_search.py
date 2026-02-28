"""
linear_search.py

In this module, we implement the Linear Search algorithm and provide a flexible,
well-documented utility for scanning lists of dictionaries or objects.

Theory and Explanation
----------------------
1. Linear Search is the simplest searching algorithm.
2. It works by sequentially checking each element of a list/array until
   a match is found—or, when used as a filter, until all elements are checked.
3. Time Complexity: O(n) per query.

Why Linear Search?
------------------
- Easy to implement and reason about.
- Works for small datasets or when data is unsorted.
- Requires no preprocessing (no sort or index), making it ideal for one-off scans.

Milestone 1 (Guidance)
----------------------
Implement a function that searches for a file (or any item) by its attribute.
For instance, search by 'name' or 'size' in your file records.

Implementation Hints
--------------------
- Accept a list (or any iterable) of items (e.g., `file_records`) and the `value` you seek.
- Iterate over each item:
  * For dict records, use `record.get(attribute)` to access the attribute.
  * For object records, use `getattr(record, attribute, default)` to access the attribute safely.
- If the attribute's value matches the target `value`, collect the record.
- Return all matches (a list). If none match, return an empty list.

Edge Cases to Consider
----------------------
- Records might be a mix of dicts and objects.
- The requested `attribute` may be missing for some records.
- No matches: return an empty list (do not raise).
- Optional normalization (e.g., case-insensitive matching) can be helpful.
- Optional custom comparators for non-trivial equality checks.

Advanced Features
-----------------
- Early termination is generally NOT applicable when acting as a *filter* (find ALL matches);
  you must scan the entire list.
- However, if the caller explicitly caps the number of matches needed (e.g., first K),
  early termination is valid. This module exposes an optional `max_results` parameter for that case.

Examples
--------
Using dictionaries:
>>> files = [
...     {"name": "report.docx", "size": 2000},
...     {"name": "data.csv", "size": 1500},
...     {"name": "Report.docx", "size": 3000},
... ]
>>> # Exact (case-sensitive) match
>>> linear_search(files, "name", "report.docx")
[{'name': 'report.docx', 'size': 2000}]
>>> # Case-insensitive match via normalization
>>> linear_search(files, "name", "report.docx", normalize=lambda s: s.lower())
[{'name': 'report.docx', 'size': 2000}, {'name': 'Report.docx', 'size': 3000}]

Using objects:
>>> class File:
...     def __init__(self, name, size):
...         self.name = name
...         self.size = size
>>> records = [File("log.txt", 500), File("data.csv", 1500)]
>>> [f.name for f in linear_search(records, "size", 1500)]
['data.csv']
"""

from typing import Any, Callable, Iterable, List, Optional


def linear_search(
    file_records: Iterable[Any],
    attribute: str,
    value: Any,
    *,
    max_results: Optional[int] = None,
    normalize: Optional[Callable[[Any], Any]] = None,
    comparator: Optional[Callable[[Any, Any], bool]] = None,
    on_missing: str = "skip",
) -> List[Any]:
    """
    Perform a linear search over `file_records` and return all records whose
    `attribute` equals `value`, with robust handling for dicts/objects, missing
    attributes, and optional normalization/comparators.

    Parameters
    ----------
    file_records : Iterable[Any]
        Iterable of records. Each record can be a dictionary or an object.
    attribute : str
        The attribute/key name to match against (e.g., 'name', 'size').
    value : Any
        The target value to be matched.

    Keyword-only Parameters
    -----------------------
    max_results : Optional[int], default None
        If provided, stop once this many matches have been collected.
        Use this to enable *safe* early termination when you only need up to K results.
        Leave as None to scan the full iterable (filter semantics).
    normalize : Optional[Callable[[Any], Any]], default None
        A function applied to both the attribute value and the target before comparison.
        Example: `str.lower` for case-insensitive string matching, or a lambda to trim strings.
    comparator : Optional[Callable[[Any, Any], bool]], default None
        A custom equality predicate. Defaults to Python's `==`.
        Signature: `comparator(left, right) -> bool`.
    on_missing : {"skip", "match_none", "raise"}, default "skip"
        Policy for records missing the requested `attribute`:
        - "skip": ignore records without the attribute (recommended default).
        - "match_none": treat missing attribute as `None` and compare.
        - "raise": raise KeyError/AttributeError when attribute is missing.

    Returns
    -------
    List[Any]
        A list of records that satisfy the equality predicate.
        Returns an empty list if no matches are found.

    Notes
    -----
    - Complexity: O(n) over the input iterable.
    - Because this function acts as a filter by default, it *does not* exit early.
      Early termination only occurs if `max_results` is set (find first K matches).
    - Robust to mixed record types (dicts and objects).

    Examples
    --------
    Case-insensitive search on dicts:
    >>> files = [{"name": "A.txt"}, {"name": "a.TXT"}, {"name": "b.txt"}]
    >>> linear_search(files, "name", "a.txt", normalize=lambda s: s.lower())
    [{'name': 'A.txt'}, {'name': 'a.TXT'}]

    First match only:
    >>> linear_search(files, "name", "a.txt", normalize=lambda s: s.lower(), max_results=1)
    [{'name': 'A.txt'}]
    """
    results: List[Any] = []

    # Equality predicate: custom comparator if provided; otherwise default ==
    eq = comparator if comparator is not None else lambda a, b: a == b

    # Normalizer: identity if none is provided
    if normalize is None:
        def _norm(x: Any) -> Any:
            return x
    else:
        def _norm(x: Any) -> Any:
            return normalize(x)

    target_norm = _norm(value)

    for record in file_records:
        # --- Attribute extraction (dicts vs objects) with on_missing policy ---
        has_attr = False
        attr_val = None

        if isinstance(record, dict):
            if attribute in record:
                has_attr = True
                attr_val = record[attribute]
        else:
            # getattr with a sentinel to distinguish between present/missing
            sentinel = object()
            extracted = getattr(record, attribute, sentinel)
            if extracted is not sentinel:
                has_attr = True
                attr_val = extracted

        if not has_attr:
            if on_missing == "skip":
                # Simply ignore this record
                continue
            elif on_missing == "match_none":
                attr_val = None
            elif on_missing == "raise":
                # Raise an informative error based on record type
                if isinstance(record, dict):
                    raise KeyError(f"Missing key '{attribute}' in record: {record}")
                raise AttributeError(f"Missing attribute '{attribute}' in record: {record!r}")
            else:
                # Defensive fallback for unrecognized policy
                continue

        # --- Comparison with normalization and optional comparator ---
        if eq(_norm(attr_val), target_norm):
            results.append(record)
            # Optional early termination when caller only needs up to K results
            if max_results is not None and len(results) >= max_results:
                break

    # Return all collected matches (empty list if none)
    return results
