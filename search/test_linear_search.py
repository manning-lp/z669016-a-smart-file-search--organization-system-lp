from unittest import TestCase

from search.linear_search import linear_search
from test import FileRecord


def contains(a, b):
    return b in a


class Test(TestCase):
    def setUp(self):
        self.file_records = [
            FileRecord("file1.txt", 150, "2023-11-01"),
            FileRecord("file2.jpg", 2000, "2023-10-12"),
            FileRecord("file3.pdf", 500, "2023-10-15"),
            FileRecord("file4.mp3", 8000, "2023-09-01"),
            FileRecord("file5.docx", 300, "2023-11-02"),
            {"name": "FILE3.PDF", "size": 500, "date": "2023-10-15"},
            {"size": 500, "date": "2023-10-15"},
        ]

    def test_linear_search_existing_attribute(self):
        result = linear_search(self.file_records, "size", 500)
        self.assertEqual(3, len(result))

    def test_linear_search_existing_not_normalized(self):
        result = linear_search(self.file_records, "name", "file3.pdf")
        self.assertEqual(1, len(result))

    def test_linear_search_existing_normalized(self):
        result = linear_search(self.file_records, "name", "file3.pdf", normalize=str.lower)
        self.assertEqual(2, len(result))

    def test_linear_search_existing_normalized_comparator(self):
        result = linear_search(self.file_records, "name", "pdf", normalize=str.lower, comparator=contains)
        self.assertEqual(2, len(result))

    def test_linear_search_existing_normalized_comparator_max(self):
        result = linear_search(self.file_records, "name", "file", normalize=str.lower, comparator=contains)
        self.assertEqual(6, len(result))
        result = linear_search(self.file_records, "name", "file", normalize=str.lower, comparator=contains,
                               max_results=1)
        self.assertEqual(1, len(result))

    def test_linear_search_nonexistent(self):
        result = linear_search(self.file_records, "name", "file6.pdf")
        self.assertEqual(0, len(result))

    def test_linear_search_invalid_attribute(self):
        with self.assertRaises(AttributeError):
            linear_search(self.file_records, "invalid", "file3.pdf", on_missing="raise")

    def test_linear_search_invalid_attribute_on_dict(self):
        with self.assertRaises(KeyError):
            linear_search(self.file_records, "name", "file3.pdf", on_missing="raise")

    def test_linear_search_invalid_attribute_skip(self):
        result = linear_search(self.file_records, "invalid", "file3.pdf", on_missing="skip")
        self.assertEqual(0, len(result))

    def test_linear_search_invalid_attribute_on_dict_skip(self):
        result = linear_search(self.file_records, "name", "file3.pdf", on_missing="skip")
        self.assertEqual(1, len(result))

    def test_linear_search_invalid_attribute_none(self):
        with self.assertRaises(TypeError):
            linear_search(self.file_records, "invalid", "file3.pdf", comparator=contains, on_missing="match_none")

    def test_linear_search_empty(self):
        result = linear_search([], "name", "file3.pdf", on_missing="error")
        self.assertEqual(0, len(result))

    def test_linear_search_invalid_on_missing(self):
        with self.assertRaises(ValueError):
            linear_search(self.file_records, "invalid", "file3.pdf", on_missing="invalid")

    def test_linear_search_all_none_so_all_valid(self):
        result = linear_search(self.file_records, "invalidname", None, on_missing="match_none")
        self.assertEqual(7, len(result))

    def test_linear_search_invalid_comparator(self):
        with self.assertRaises(TypeError):
            linear_search(self.file_records, "name", "file3.pdf", comparator="a")
