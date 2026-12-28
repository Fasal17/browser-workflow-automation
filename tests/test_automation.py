import unittest
from types import SimpleNamespace
from automation import select_new_window

def window(handle, title):
    return SimpleNamespace(_hWnd=handle, title=title)

class WindowTests(unittest.TestCase):
    def test_never_close_preexisting_matching_window(self):
        self.assertIsNone(select_new_window([window(1, "GitHub")], {1}, "github"))

    def test_only_unique_new_match(self):
        new = window(2, "GitHub")
        self.assertIs(select_new_window([window(1, "GitHub"), new], {1}, "github"), new)

    def test_ambiguous_matches(self):
        self.assertIsNone(select_new_window([window(3, "GitHub"), window(4, "GitHub")], set(), "github"))
