import unittest
from crossword import Word, CrosswordGrid, Puzzle


class TestWord(unittest.TestCase):
    def test_word_initialization(self):
        word = Word(word="HELLO", row=0, col=0, direction="across", clue="A greeting")
        self.assertEqual(word.word, "HELLO")
        self.assertEqual(word.row, 0)
        self.assertEqual(word.col, 0)
        self.assertEqual(word.direction, "across")
        self.assertEqual(word.length, 5)
        self.assertEqual(word.clue, "A greeting")

    def test_word_initialization_down(self):
        word = Word(word="WORLD", row=0, col=0, direction="down", clue="The planet")
        self.assertEqual(word.direction, "down")
        self.assertEqual(word.length, 5)


class TestCrosswordGrid(unittest.TestCase):
    def test_grid_initialization(self):
        grid = CrosswordGrid(5)
        self.assertEqual(grid.size, 5)
        self.assertEqual(len(grid.grid), 5)
        self.assertEqual(len(grid.grid[0]), 5)
        for row in grid.grid:
            for cell in row:
                self.assertIsNone(cell)

    def test_grid_set_and_get_cell(self):
        grid = CrosswordGrid(5)
        grid.set_cell(0, 0, 'A')
        self.assertEqual(grid.get_cell(0, 0), 'A')

    def test_get_cell_out_of_bounds(self):
        grid = CrosswordGrid(5)
        self.assertIsNone(grid.get_cell(-1, 0))
        self.assertIsNone(grid.get_cell(0, -1))
        self.assertIsNone(grid.get_cell(5, 0))
        self.assertIsNone(grid.get_cell(0, 5))

    def test_is_valid_placement_across_success(self):
        grid = CrosswordGrid(5)
        word = Word(word="HELLO", row=0, col=0, direction="across")
        self.assertTrue(grid.is_valid_placement(word))

    def test_is_valid_placement_across_overlap(self):
        grid = CrosswordGrid(5)
        grid.set_cell(0, 0, 'H')
        word = Word(word="HELLO", row=0, col=0, direction="across")
        self.assertTrue(grid.is_valid_placement(word))

    def test_is_valid_placement_across_conflict(self):
        grid = CrosswordGrid(5)
        grid.set_cell(0, 1, 'X')
        word = Word(word="HELLO", row=0, col=0, direction="across")
        self.assertFalse(grid.is_valid_placement(word))

    def test_is_valid_placement_down_success(self):
        grid = CrosswordGrid(5)
        word = Word(word="WORLD", row=0, col=0, direction="down")
        self.assertTrue(grid.is_valid_placement(word))

    def test_is_valid_placement_out_of_bounds(self):
        grid = CrosswordGrid(5)
        word = Word(word="HELLO", row=3, col=3, direction="across")
        self.assertFalse(grid.is_valid_placement(word))

    def test_is_valid_placement_negative_position(self):
        grid = CrosswordGrid(5)
        word = Word(word="HELLO", row=-1, col=0, direction="across")
        self.assertFalse(grid.is_valid_placement(word))

    def test_place_word(self):
        grid = CrosswordGrid(5)
        word = Word(word="HELLO", row=0, col=0, direction="across")
        grid.place_word(word)
        for i, char in enumerate("HELLO"):
            self.assertEqual(grid.get_cell(0, i), char)

    def test_place_word_down(self):
        grid = CrosswordGrid(5)
        word = Word(word="WORLD", row=0, col=0, direction="down")
        grid.place_word(word)
        for i, char in enumerate("WORLD"):
            self.assertEqual(grid.get_cell(i, 0), char)

    def test_place_word_updates_placed_words(self):
        grid = CrosswordGrid(5)
        word = Word(word="HELLO", row=0, col=0, direction="across")
        grid.place_word(word)
        self.assertEqual(len(grid.placed_words), 1)
        self.assertEqual(grid.placed_words[0].word, "HELLO")

    def test_display_grid(self):
        grid = CrosswordGrid(3)
        word = Word(word="CAT", row=0, col=0, direction="across")
        grid.place_word(word)
        output = grid.display()
        self.assertIn("C", output)
        self.assertIn("A", output)
        self.assertIn("T", output)


class TestPuzzle(unittest.TestCase):
    def test_puzzle_initialization(self):
        words = [
            Word(word="HELLO", row=0, col=0, direction="across", clue="Greeting"),
            Word(word="WORLD", row=0, col=0, direction="down", clue="Planet")
        ]
        puzzle = Puzzle(words)
        self.assertEqual(len(puzzle.words), 2)
        self.assertFalse(puzzle.solved)

    def test_add_clue(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        puzzle.add_clue(words[0], "A greeting")
        self.assertEqual(puzzle.clues_across[1], "A greeting")

    def test_validate_entry_correct(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        puzzle.grid.place_word(words[0])
        self.assertTrue(puzzle.validate_entry(words[0], "HELLO"))

    def test_validate_entry_incorrect(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        puzzle.grid.place_word(words[0])
        self.assertFalse(puzzle.validate_entry(words[0], "WORLD"))

    def test_validate_entry_wrong_length(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        puzzle.grid.place_word(words[0])
        self.assertFalse(puzzle.validate_entry(words[0], "HI"))

    def test_check_completion_all_filled(self):
        words = [Word(word="HI", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        puzzle.grid.place_word(words[0])
        self.assertTrue(puzzle.check_completion())

    def test_check_completion_not_filled(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        self.assertFalse(puzzle.check_completion())

    def test_get_word_by_number_across(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across", clue="Test")]
        puzzle = Puzzle(words)
        found = puzzle.get_word_by_number(1, "across")
        self.assertEqual(found.word, "HELLO")

    def test_get_word_by_number_down(self):
        words = [Word(word="WORLD", row=0, col=0, direction="down", clue="Test")]
        puzzle = Puzzle(words)
        found = puzzle.get_word_by_number(1, "down")
        self.assertEqual(found.word, "WORLD")

    def test_get_word_by_number_not_found(self):
        words = [Word(word="HELLO", row=0, col=0, direction="across")]
        puzzle = Puzzle(words)
        found = puzzle.get_word_by_number(99, "across")
        self.assertIsNone(found)


if __name__ == '__main__':
    unittest.main()
