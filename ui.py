import os
from crossword import Word, CrosswordGrid, Puzzle


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def create_sample_puzzle():
    grid = CrosswordGrid(10)
    words = []
    puzzle = Puzzle(words)

    words_data = [
        ("PYTHON", 0, 0, 'across', "A programming language"),
        ("ALGO", 1, 2, 'down', "Short for algorithm"),
        ("GAME", 1, 0, 'across', "Activity for entertainment"),
        ("GRID", 1, 5, 'down', "A network of lines"),
        ("LINE", 2, 5, 'across', "Straight path"),
        ("NEAT", 3, 0, 'across', "Clean or organized"),
        ("RATE", 2, 4, 'down', "Speed or pace"),
        ("TAR", 3, 2, 'down', "Black viscous substance"),
        ("ART", 4, 2, 'across', "Creative expression"),
        ("READ", 4, 4, 'across', "Interpret written words"),
        ("DAR", 4, 7, 'down', "African river"),
        ("RED", 5, 7, 'across', "Color of blood"),
    ]

    for word_data in words_data:
        word_obj = Word(*word_data)
        grid.place_word(word_obj)
        words.append(word_obj)

    puzzle = Puzzle(words)
    return grid, puzzle


def display_clues(puzzle):
    print("\n=== CLUES ===")
    
    print("\nACROSS:")
    for i, word in enumerate(puzzle.words):
        if word.direction == 'across':
            clue_num = i + 1
            print(f"{clue_num}. {word.clue}")
    
    print("\nDOWN:")
    for i, word in enumerate(puzzle.words):
        if word.direction == 'down':
            clue_num = i + 1
            print(f"{clue_num}. {word.clue}")


def display_grid(grid, user_answers):
    print("\n=== CROSSWORD PUZZLE ===")
    print("\n+" + "---+" * grid.size)
    for row in range(grid.size):
        row_str = "|"
        for col in range(grid.size):
            cell = grid.grid[row][col]
            if cell == ' ':
                row_str += "   |"
            else:
                answer = user_answers.get((row, col), cell)
                row_str += f" {answer} |"
        print(row_str)
        print("+" + "---+" * grid.size)


def get_user_input():
    while True:
        try:
            clue_num = input("\nEnter clue number (or 'q' to quit): ").strip()
            if clue_num.lower() == 'q':
                return None, None, None
            
            clue_num = int(clue_num)
            
            direction = input("Enter direction (A=Across, D=Down): ").strip().upper()
            if direction not in ['A', 'D']:
                print("Invalid direction. Please enter A or D.")
                continue
            
            direction_full = 'across' if direction == 'A' else 'down'
            
            answer = input("Enter your answer: ").strip()
            if not answer:
                print("Answer cannot be empty.")
                continue
            
            return clue_num, direction_full, answer.upper()
        except ValueError:
            print("Please enter a valid number for the clue.")


def validate_word_placement(grid, puzzle, clue_num, direction, answer):
    word_obj = puzzle.get_word_by_number(clue_num, direction)
    if word_obj is None:
        return None, f"No word found for clue {clue_num} {direction}"
    
    if len(answer) != word_obj.length:
        return None, f"Answer must be {word_obj.length} letters long"
    
    for i, char in enumerate(answer):
        row = word_obj.row + (i if direction == 'down' else 0)
        col = word_obj.col + (i if direction == 'across' else 0)
        existing = grid.get_cell(row, col)
        if existing != ' ' and existing != char:
            return None, f"Conflict at position ({row}, {col})"
    
    return word_obj, None


def main():
    print("=" * 50)
    print("       CROSSWORD PUZZLE SOLVER")
    print("=" * 50)
    
    grid, puzzle = create_sample_puzzle()
    user_answers = {}
    
    while True:
        clear_screen()
        display_grid(grid, user_answers)
        display_clues(puzzle)
        
        print("\n" + "=" * 50)
        
        clue_num, direction, answer = get_user_input()
        
        if clue_num is None:
            print("\nThanks for playing!")
            break
        
        word_obj, error = validate_word_placement(grid, puzzle, clue_num, direction, answer)
        
        if error:
            print(f"\n❌ {error}")
            input("Press Enter to try again...")
            continue
        
        for i, char in enumerate(answer):
            row = word_obj.row + (i if direction == 'down' else 0)
            col = word_obj.col + (i if direction == 'across' else 0)
            user_answers[(row, col)] = char
        
        print(f"\n✓ Answer accepted!")
        
        if puzzle.check_completion(grid):
            clear_screen()
            display_grid(grid, user_answers)
            print("\n" + "=" * 50)
            print("🎉 CONGRATULATIONS! PUZZLE COMPLETED! 🎉")
            print("=" * 50)
            break
        
        input("Press Enter to continue...")


if __name__ == "__main__":
    main()
