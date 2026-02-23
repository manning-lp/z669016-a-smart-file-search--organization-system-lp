"""
linear_search.py

BEFORE VERSION (Scaffold for Learners)
--------------------------------------
This file is intentionally over-documented and scaffolded to guide you through
implementing a robust **Linear Search** that works on both dictionaries and
objects, with optional advanced features. Follow the step-by-step TODOs inside
the function. Do not change the function name or parameters.

What you'll build
-----------------
A function that scans a list/iterable of records and returns **all** records
whose given `attribute` equals `value`. It must:
- Work with **dicts** and **objects**
- Handle **missing attributes** according to a caller-selected policy
- Optionally perform **normalization** (e.g., case-insensitive)
- Optionally use a **custom comparator** (instead of `==`)
- Optionally **stop early** if the caller asks for only the first *K* matches

Theory & Complexity (quick recap)
---------------------------------
- Linear Search checks each element one-by-one.
- Time complexity: **O(n)** for n records (per query).
- Space complexity: **O(k)**, where k is the number of matches collected.

Why linear search here?
-----------------------
- No sorting or indexing required; great for one-off scans or small/unsorted data.
- As a **filter** that returns *all* matches, you typically cannot exit early.
  Early exit only makes sense when the caller explicitly caps results (e.g., K=1).

Milestone Guidance (very explicit)
----------------------------------
1) **Basic filter** (must-have)
   - Iterate over `file_records`.
   - For each record, fetch the value of `attribute`.
     * Dict: `record.get(attribute)` (or `record[attribute]` if you already checked the key exists).
     * Object: `getattr(record, attribute, default)`.
   - Compare to the target `value`. If equal, append record to results.
   - Return the list of all matches.

2) **Edge cases** (must-have)
   - Missing attribute:
     * Skip the record (default behavior),
     * OR treat missing as `None` and compare,
     * OR raise a helpful error.
   - Mixed record types (dicts + objects) in the same list.
   - No matches → return `[]`.

3) **Advanced options** (nice-to-have but requested here)
   - `normalize`: a function applied to both sides before comparison
     (e.g., `str.lower` to make string comparisons case-insensitive).
   - `comparator`: a custom function `(left, right) -> bool` in place of `==`.
   - `max_results`: if provided, stop once you’ve collected that many matches.

Suggested step-by-step plan (match the TODOs below)
---------------------------------------------------
A. Set up helpers:
   - `eq`: the equality predicate (use `comparator` if provided, else `==`).
   - `_norm`: the normalization function (identity if `normalize` is None).
   - Precompute `target_norm = _norm(value)` once outside the loop.

B. Loop through `file_records`:
   - Detect record type:
     * If dict: check if key exists; if not, follow `on_missing` policy.
     * If object: use `getattr` with a **sentinel** to detect truly missing attributes.
   - Normalize the extracted attribute value with `_norm`.
   - Compare with `target_norm` using `eq`.
   - On match: append to `results`; if `max_results` is set and reached, **break**.

C. Return `results`.

Common pitfalls (avoid these)
-----------------------------
- Calling `getattr(..., None)` and treating `None` as “missing” can be ambiguous
  if `None` is a *valid* stored value. Use a unique **sentinel object** first.
- Forgetting to normalize both sides (attribute AND target) if `normalize` is used.
- Exiting early without `max_results` (you’d miss later matches).
- Raising errors for missing attributes when the policy says to skip.

Try-it-yourself examples (once implemented)
-------------------------------------------
Dicts:
    files = [
        {"name": "report.docx", "size": 2000},
        {"name": "data.csv",    "size": 1500},
        {"name": "Report.docx", "size": 3000},
    ]
    # Exact match
    linear_search(files, "name", "report.docx")
    # Case-insensitive
    linear_search(files, "name", "report.docx", normalize=str.lower)
    # First match only
    linear_search(files, "name", "report.docx", normalize=str.lower, max_results=1)

Objects:
    class File:
        def __init__(self, name, size):
            self.name = name
            self.size = size

    records = [File("log.txt", 500), File("data.csv", 1500)]
    linear_search(records, "size", 1500)

Stretch ideas (optional, not required now)
------------------------------------------
- Add type validation and more descriptive exceptions.
- Support multiple attributes (e.g., match by {'name': 'x', 'size': 123}).
- Provide a tiny index builder for repeated queries on static data.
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
    Return all records in `file_records` whose `attribute` equals `value`,
    with robust handling of dicts/objects, missing attributes, and optional
    normalization/comparator/early termination.

    Parameters
    ----------
    file_records : Iterable[Any]
        Iterable of records. Each record can be a dict or an object.
    attribute : str
        Attribute (or key) name to compare.
    value : Any
        Target value to match.

    Keyword-only Parameters
    -----------------------
    max_results : Optional[int], default None
        If provided, stop once this many matches are found (enables safe early exit).
    normalize : Optional[Callable[[Any], Any]], default None
        Apply to both sides before comparison (e.g., `str.lower`).
    comparator : Optional[Callable[[Any, Any], bool]], default None
        Custom predicate for equality; falls back to `==` if not provided.
    on_missing : {"skip", "match_none", "raise"}, default "skip"
        Policy when a record lacks the requested attribute.

    Raises
    ------
    ValueError
        If `on_missing` is not one of {'skip', 'match_none', 'raise'}.
    KeyError
        If `on_missing` is 'raise' while the record is a dict and missing the attribute (key).
    AttributeError
        If `on_missing` is 'raise' while the record is an object and missing the attribute.

    Returns
    -------
    List[Any]
        All matching records (or the first K if `max_results` is set).
    """

    # short circuit if no records
    if not file_records:
        return []

    # raise an exception if on_missing is not one of the expected values
    if not on_missing in {"skip", "match_none", "raise"}:
        raise ValueError(f"Invalid on_missing policy: {on_missing}. Expected one of {'skip', 'match_none', 'raise'}")

    results = []

    eq = comparator if comparator is not None else (lambda a, b: a == b)

    def _norm(x: Any) -> Any:
        # Don't call normalize if x is None as it could raise an exception
        return normalize(x) if normalize else x

    target_norm = _norm(value)

    for file_record in file_records:
        attr_val = None
        if isinstance(file_record, dict):
            if attribute in file_record:
                attr_val = file_record[attribute]
            else:
                if on_missing == "skip":
                    continue
                elif on_missing == "raise":
                    raise KeyError(f"Record {file_record} is missing key '{attribute}'")
        else:
            if hasattr(file_record, attribute):
                attr_val = getattr(file_record, attribute)
            else:
                if on_missing == "skip":
                    continue
                elif on_missing == "raise":
                    raise AttributeError(f"Record {file_record} has no attribute '{attribute}'")

        if eq(_norm(attr_val), target_norm):
            results.append(file_record)
            if max_results is not None and len(results) >= max_results:
                break

    return results
