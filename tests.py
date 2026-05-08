import unittest
from maze import Maze


class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(
            len(m1._Maze__cells),
            num_cols,
        )
        self.assertEqual(
            len(m1._Maze__cells[0]),
            num_rows,
        )

    def test_maze_entrance_and_exit_are_open(self):
        num_cols = 4
        num_rows = 3
        maze = Maze(0, 0, num_rows, num_cols, 10, 10, seed=1)
        cells = maze._Maze__cells

        self.assertFalse(cells[0][0].has_top_wall)
        self.assertFalse(cells[num_cols - 1][num_rows - 1].has_bottom_wall)

    def test_maze_resets_all_visited_flags_after_generation(self):
        num_cols = 6
        num_rows = 5
        maze = Maze(0, 0, num_rows, num_cols, 10, 10, seed=2)

        for column in maze._Maze__cells:
            for cell in column:
                self.assertFalse(cell.visited)

    def test_seed_produces_repeatable_wall_layout(self):
        seed = 42
        m1 = Maze(0, 0, 4, 4, 10, 10, seed=seed)
        m2 = Maze(0, 0, 4, 4, 10, 10, seed=seed)

        for i in range(4):
            for j in range(4):
                c1 = m1._Maze__cells[i][j]
                c2 = m2._Maze__cells[i][j]
                self.assertEqual(c1.has_left_wall, c2.has_left_wall)
                self.assertEqual(c1.has_right_wall, c2.has_right_wall)
                self.assertEqual(c1.has_top_wall, c2.has_top_wall)
                self.assertEqual(c1.has_bottom_wall, c2.has_bottom_wall)

if __name__ == "__main__":
    unittest.main()
