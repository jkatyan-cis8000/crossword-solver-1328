from typing import List, Dict, Optional


class Word:
    def __init__(self, word: str, row: int, col: int, direction: str, clue: str = ""):
        self.word = word.upper()
        self.row = row
        self.col = col
        self.direction = direction
        self.clue = clue
        self.length = len(word)
        self.number: Optional[int] = None

    def get_cells(self) -> List[tuple]:
        cells = []
        for i in range(self.length):
            if self.direction == "across":
                cells.append((self.row, self.col + i))
            else:
                cells.append((self.row + i, self.col))
        return cells


class CrosswordGrid:
    def __init__(self, size: int):
        self.size = size
        self.grid: List[List[Optional[str]]] = [[None for _ in range(size)] for _ in range(size)]
        self.placed_words: List[Word] = []

    def get_cell(self, row: int, col: int) -> Optional[str]:
        if 0 <= row < self.size and 0 <= col < self.size:
            return self.grid[row][col]
        return None

    def set_cell(self, row: int, col: int, char: str) -> None:
        if 0 <= row < self.size and 0 <= col < self.size:
            self.grid[row][col] = char

    def is_valid_placement(self, word: Word) -> bool:
        if word.row < 0 or word.col < 0:
            return False
        if word.direction == "across":
            if word.col + word.length > self.size:
                return False
            if word.row >= self.size:
                return False
            for i, char in enumerate(word.word):
                cell_char = self.get_cell(word.row, word.col + i)
                if cell_char is not None and cell_char != char:
                    return False
        else:
            if word.row + word.length > self.size:
                return False
            if word.col >= self.size:
                return False
            for i, char in enumerate(word.word):
                cell_char = self.get_cell(word.row + i, word.col)
                if cell_char is not None and cell_char != char:
                    return False
        return True

    def place_word(self, word: Word) -> bool:
        if not self.is_valid_placement(word):
            return False
        for i, char in enumerate(word.word):
            self.set_cell(word.row + (i if word.direction == "down" else 0),
                         word.col + (i if word.direction == "across" else 0), char)
        word.number = len(self.placed_words) + 1
        self.placed_words.append(word)
        return True

    def display(self) -> str:
        output = []
        for row in self.grid:
            row_str = ""
            for cell in row:
                if cell is None:
                    row_str += "."
                else:
                    row_str += cell
            output.append(row_str)
        return "\n".join(output)


class Puzzle:
    def __init__(self, words: List[Word]):
        self.words = words
        self.grid = CrosswordGrid(max(w.row + w.length + 1 if w.direction == "down" else w.col + w.length + 1 for w in words) if words else 15)
        self.clues_across: Dict[int, str] = {}
        self.clues_down: Dict[int, str] = {}
        self.solved = False
        self._assign_numbers()

    def _assign_numbers(self) -> None:
        sorted_words = sorted(self.words, key=lambda w: (w.row, w.col))
        number = 1
        for word in sorted_words:
            word.number = number
            number += 1

    def add_clue(self, word: Word, clue: str) -> None:
        if word.direction == "across":
            self.clues_across[word.number] = clue
        else:
            self.clues_down[word.number] = clue

    def validate_entry(self, word: Word, entry: str) -> bool:
        if len(entry) != word.length:
            return False
        for i, char in enumerate(entry.upper()):
            expected_char = word.word[i]
            if char != expected_char:
                return False
        return True

    def check_completion(self, grid: Optional[CrosswordGrid] = None) -> bool:
        if grid is None:
            grid = self.grid
        for word in self.words:
            for i, char in enumerate(word.word):
                cell_char = grid.get_cell(word.row + (i if word.direction == "down" else 0),
                                          word.col + (i if word.direction == "across" else 0))
                if cell_char is None or cell_char != char:
                    return False
        self.solved = True
        return True

    def get_word_by_number(self, number: int, direction: str) -> Optional[Word]:
        for word in self.words:
            if word.number == number and word.direction == direction:
                return word
        return None
