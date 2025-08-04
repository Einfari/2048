# 2048

A Python implementation of the popular 2048 puzzle game, playable in the console/terminal.

## Features

- **Classic 2048 Gameplay**: Combine tiles with the same numbers to reach 2048
- **Beautiful Console Interface**: Clean, Unicode-based board display with borders
- **Score Tracking**: Keep track of your current score
- **Win/Lose Detection**: Automatic detection of win (reaching 2048) and game over conditions
- **Flexible Controls**: Multiple input options (W/A/S/D, arrow symbols, or full words)
- **Play Again Option**: Restart the game without closing the program
- **Cross-Platform**: Works on Windows, macOS, and Linux

## How to Play

1. Use the directional controls to slide tiles across the board
2. When two tiles with the same number touch, they merge into one
3. Try to create a tile with the number 2048 to win
4. The game ends when you can't make any more moves

### Controls

- **W** or **↑**: Move tiles up
- **S** or **↓**: Move tiles down  
- **A** or **←**: Move tiles left
- **D** or **→**: Move tiles right
- **Q**: Quit the game

You can also type full words like "up", "down", "left", "right", "quit", or "exit".

## Installation & Usage

### Prerequisites

- Python 3.6 or higher (uses only standard library modules)

### Running the Game

1. Clone this repository or download the `game2048.py` file
2. Open a terminal/command prompt
3. Navigate to the directory containing the game
4. Run the game:

```bash
# Option 1: Direct execution (if made executable)
./game2048.py

# Option 2: Using Python interpreter
python3 game2048.py

# Option 3: On Windows
python game2048.py
```

## Game Rules

- **Starting Position**: The game begins with two random tiles (2 or 4) on a 4×4 grid
- **Moving**: All tiles slide as far as possible in the chosen direction
- **Merging**: When two tiles with the same number collide, they merge into a tile with double the value
- **New Tiles**: After each move, a new tile (2 or 4) appears in a random empty spot
- **Winning**: Reach the 2048 tile to win (but you can continue playing for higher scores!)
- **Losing**: The game ends when the grid is full and no more moves are possible

## Technical Details

The game is implemented as a single Python class (`Game2048`) with the following key methods:

- **Movement Logic**: Separate methods for each direction that handle tile compression and merging
- **Board Management**: Matrix operations including transposition for up/down movements
- **Game State**: Win/lose detection and score tracking
- **User Interface**: Console-based display with Unicode box drawing characters

## Example Gameplay

```
==================================================
2048 GAME - Score: 124
==================================================

┌────────┬────────┬────────┬────────┐
│        │   2    │        │   4    │
├────────┼────────┼────────┼────────┤
│   4    │   8    │   2    │        │
├────────┼────────┼────────┼────────┤
│        │        │   4    │   2    │
├────────┼────────┼────────┼────────┤
│   2    │        │        │   8    │
└────────┴────────┴────────┴────────┘

Controls:
W/↑: Move Up    S/↓: Move Down
A/←: Move Left  D/→: Move Right
Q: Quit Game

Enter your move: 
```

## License

This is a free and open implementation of 2048. Feel free to modify and distribute as needed.

## Contributing

Feel free to submit issues or pull requests to improve the game!
