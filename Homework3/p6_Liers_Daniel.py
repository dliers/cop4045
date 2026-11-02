"""Daniel Liers
Z23716566"""
from __future__ import annotations
import unittest

class Entry:
    """Represent a named file-system entry with an optional parent."""

    def __init__(self, name: str) -> None:
        """Initialize an entry with a name and no parent."""
        self.name: str = name
        self._parent: Entry | None = None

    def parent(self) -> Entry | None:
        """Return the parent entry, or None for the root."""
        return self._parent

    def size(self) -> int:
        """Return the size of an entry, defined by subclasses."""
        raise NotImplementedError("Subclasses must implement size().")

    def absolute_path(self) -> list[Entry]:
        """Recursively return the path from this entry to the root."""
        if self._parent is None:
            return [self]

        return [self] + self._parent.absolute_path()


class File(Entry):
    """Represent a file with a size measured in bytes."""

    def __init__(self, name: str, bytes_used: int) -> None:
        """Initialize a file with a name and nonnegative size."""
        super().__init__(name)

        if bytes_used < 0:
            raise ValueError("bytes_used cannot be negative")

        self.bytes_used: int = bytes_used

    def size(self) -> int:
        """Return the number of bytes used by this file."""
        return self.bytes_used


class Folder(Entry):
    """Represent a folder containing files and other folders."""

    def __init__(self, name: str) -> None:
        """Initialize an empty folder."""
        super().__init__(name)
        self._children: list[Entry] = []

    def add(self, entry: Entry) -> None:
        """Add a child entry and assign its parent."""
        self._children.append(entry)
        entry._parent = self

    def children(self) -> tuple[Entry, ...]:
        """Return all immediate children as a tuple."""
        return tuple(self._children)

    def size(self) -> int:
        """Return the total size of all files and nested folders."""
        total = 0

        for child in self._children:
            total += child.size()

        return total


def find_large_files(entry: Entry, minimum_size: int) -> list[File]:
    """Return all files whose sizes are at least minimum_size."""

    if isinstance(entry, File):
        if entry.size() >= minimum_size:
            return [entry]

        return []

    
    if isinstance(entry, Folder):
        results: list[File] = []

        for child in entry.children():
            results.extend(find_large_files(child, minimum_size))

        return results

    return []


def build_hierarchy() -> tuple[Folder, File, File, File, File]:
    """Create a university folder hierarchy with nested files."""

    university = Folder("University")
    courses = Folder("Courses")
    python = Folder("Python")
    assignments = Folder("Assignments")

    readme = File("readme.txt", 100)
    syllabus = File("syllabus.pdf", 200)
    notes = File("notes.txt", 350)
    project = File("project.zip", 700)

    university.add(readme)
    university.add(courses)

    courses.add(syllabus)
    courses.add(python)

    python.add(notes)
    python.add(assignments)

    assignments.add(project)

    return university, readme, syllabus, notes, project


class EntryTests(unittest.TestCase):
    """Test file searching, absolute paths, and folder sizes."""

    def setUp(self) -> None:
        """Create a fresh folder hierarchy before each test."""
        self.root, self.readme, self.syllabus, self.notes, self.project = build_hierarchy()

    def test_find_large_files_from_file(self) -> None:
        """Test searching when the starting entry is a file."""
        self.assertEqual(find_large_files(self.notes, 350), [self.notes])
        self.assertEqual(find_large_files(self.notes, 351), [])

    def test_find_large_files_from_folder(self) -> None:
        """Test searching files in nested folders."""
        self.assertEqual(
            find_large_files(self.root, 300),
            [self.notes, self.project]
        )

        self.assertEqual(
            find_large_files(self.root, 600),
            [self.project]
        )

    def test_find_large_files_empty_folder(self) -> None:
        """Test searching an empty folder."""
        empty = Folder("Empty")
        self.assertEqual(find_large_files(empty, 0), [])

    def test_absolute_path_root(self) -> None:
        """Test the absolute path of the root folder."""
        self.assertEqual(self.root.absolute_path(), [self.root])

    def test_absolute_path_nested_file(self) -> None:
        """Test the absolute path of a deeply nested file."""
        assignments = self.project.parent()
        self.assertIsNotNone(assignments)

        python = assignments.parent()
        self.assertIsNotNone(python)

        courses = python.parent()
        self.assertIsNotNone(courses)

        self.assertEqual(
            self.project.absolute_path(),
            [self.project, assignments, python, courses, self.root]
        )

    def test_size_polymorphism(self) -> None:
        """Test size calculations for files and nested folders."""
        self.assertEqual(self.root.size(), 1350)
        self.assertEqual(self.project.size(), 700)


def demonstrate() -> None:
    """Demonstrate recursive sizes, file searches, and paths."""

    root, readme, syllabus, notes, project = build_hierarchy()
    print("Daniel Liers Z23716566")
    print("Total size:", root.size(), "bytes")

    for threshold in (300, 600):
        matches = find_large_files(root, threshold)

        print(
            f"Files at least {threshold} bytes:",
            [item.name for item in matches]
        )

    print(
        "Absolute path (file to root):",
        [item.name for item in project.absolute_path()]
    )


if __name__ == "__main__":
    demonstrate()
    unittest.main()
