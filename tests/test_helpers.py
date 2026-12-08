import tempfile
import unittest
from pathlib import Path

from aoc_helpers import Graph, Grid, get_input, get_nested_lists, get_two_lists, get_two_sections


class HelperFunctionsTests(unittest.TestCase):
    def test_input_readers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.txt"
            path.write_text("1\n2\n\n5\n6\n")

            self.assertEqual(get_input(path), ["1", "2", "", "5", "6"])
            self.assertEqual(get_two_sections(path, int), ([1, 2], [5, 6]))
            self.assertEqual(get_two_lists(["1 2", "3 4"]), ([1, 3], [2, 4]))
            self.assertEqual(get_nested_lists(["1 2", "3 4"]), [[1, 2], [3, 4]])

    def test_two_sections_requires_separator(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "input.txt"
            path.write_text("no separator\n")

            with self.assertRaisesRegex(RuntimeError, "No blank line separator"):
                get_two_sections(path)


class GraphTests(unittest.TestCase):
    def test_undirected_components_include_isolated_nodes(self):
        graph = Graph()
        graph.add("a", "b")
        graph.add_node("isolated")

        self.assertEqual(
            {frozenset(component) for component in graph.find_connected_components()},
            {frozenset({"a", "b"}), frozenset({"isolated"})},
        )


class GridTests(unittest.TestCase):
    def test_grid_supports_cells_and_rows(self):
        grid = Grid.from_dims((2, 3), default_value=".")
        grid[(0, 1)] = "#"

        self.assertEqual(grid[(0, 1)], "#")
        self.assertEqual(grid[0], [".", "#", "."])
        self.assertEqual(grid.num_rows, 2)
        self.assertEqual(grid.num_cols, 3)
        self.assertEqual(grid.get_column(1), ["#", "."])


if __name__ == "__main__":
    unittest.main()
