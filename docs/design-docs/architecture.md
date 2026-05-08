# Crossword Solver Architecture

## Module Structure

```
crossword-solver-1328/
├── crossword.py        # Core game logic
├── test_crossword.py   # Unit tests
├── main.py            # Entry point
└── docs/
    └── design-docs/   # Architecture documentation
```

## Core Classes

### Word Class
Represents a single word in the crossword with:
- `word`: The string value
- `row`: Starting row position
- `col`: Starting column position
- `direction`: 'across' or 'down'
- `length`: Word length
- `clue`: Associated clue text

### CrosswordGrid Class
Manages the puzzle grid state:
- `grid`: 2D list representing the puzzle
- `size`: Grid dimensions (size x size)
- `placed_words`: List of Word objects placed in the grid
- Methods:
  - `__init__(size)`: Initialize empty grid
  - `place_word(word, row, col, direction)`: Place a word
  - `get_cell(row, col)`: Get character at position
  - `set_cell(row, col, char)`: Set character at position
  - `is_valid_placement(word, row, col, direction)`: Validate placement
  - `display()`: Print grid to console

### Puzzle Class
Manages clues and validation:
- `words`: List of Word objects (all puzzle words)
- `clues_across`: Dict of clue number -> clue text for across
- `clues_down`: Dict of clue number -> clue text for down
- `solved`: Boolean indicating if puzzle is complete
- Methods:
  - `__init__(words)`: Initialize with word list
  - `add_clue(word, clue)`: Add clue for a word
  - `validate_entry(word, entry)`: Validate user entry
  - `check_completion()`: Verify all words filled
  - `get_word_by_number(number, direction)`: Retrieve word by clue number

## Dependencies

- crossword.py depends on: None (pure Python)
- test_crossword.py depends on: crossword.py
- main.py depends on: crossword.py, ui module (to be created)

## Design Decisions

1. **Word representation**: Position stored as (row, col) with direction for clarity
2. **Grid storage**: 2D list for O(1) cell access
3. **Validation**: Separate `is_valid_placement` from `place_word` for flexibility
4. **Completion check**: Puzzle tracks solved state, validated on entry
5. **No external dependencies**: Pure Python for portability
