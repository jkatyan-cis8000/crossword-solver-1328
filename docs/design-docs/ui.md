# CLI User Interface Design

## Overview
The `ui.py` module provides an interactive command-line interface for solving crossword puzzles.

## Components

### Core Functions

#### `clear_screen()`
- Clears the terminal screen for a clean display
- Uses OS-specific commands (cls for Windows, clear for Unix)

#### `create_sample_puzzle()`
- Creates a 10x10 crossword puzzle with 12 words
- Mix of 6 across and 6 down words
- Words: PYTHON, ALGO, GAME, GRID, LINE, NEAT, RATE, TAR, ART, READ, DAR, RED

#### `display_grid(grid, user_answers)`
- Renders the crossword grid to console
- Shows user-entered answers
- Displays spaces for empty cells

#### `display_clues(puzzle)`
- Lists all clues organized by direction
- Shows across clues first, then down clues
- Each clue is numbered for easy reference

#### `get_user_input()`
- Interactive prompt for word entry
- Accepts:
  - Clue number (integer)
  - Direction (A/D)
  - Answer (text)
- Returns (clue_num, direction, answer) or (None, None, None) on quit

#### `validate_word_placement(grid, puzzle, clue_num, direction, answer)`
- Validates that the answer matches the word at the specified location
- Checks answer length
- Detects conflicts with existing letters
- Returns (word_obj, None) on success or (None, error_message) on failure

### Data Flow

1. **Initialization**: `create_sample_puzzle()` sets up grid and puzzle
2. **Display**: Show current grid state and available clues
3. **Input**: Get user's word selection via prompts
4. **Validation**: Check answer against puzzle rules
5. **Update**: Apply correct answers to user_answers dict
6. **Completion Check**: Verify if puzzle is solved
7. **Loop**: Repeat until puzzle complete or user quits

## User Interaction

### Start
```
$ python main.py
```

### Gameplay
1. User sees grid with filled letters and empty cells
2. User sees numbered clues for across and down words
3. User enters:
   - Clue number (e.g., "1")
   - Direction (A for across, D for down)
   - Answer word (e.g., "PYTHON")
4. System validates and updates the grid
5. Feedback shown (✓ or error message)
6. Continue until puzzle complete

### Quit
- Enter 'q' at clue number prompt to quit

## Design Decisions

1. **Separation of concerns**: Grid display is separate from puzzle logic
2. **User answers dict**: Tracks user input separately from grid state
3. **Clear screen**: Provides a clean, game-like experience
4. **Validation**: Checks placement conflicts and word length
5. **Feedback**: Immediate visual feedback on each entry
6. **Case insensitive**: Accepts input in any case
