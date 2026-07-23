# Tic Tac Toe (Python, with AI Opponent)

A text-based Tic Tac Toe game built in Python, playable in the terminal against an AI opponent.

## Features

- Clean, bordered board display in the terminal
- Full input validation — rejects non-numeric input, out-of-range squares, and already-taken squares, without crashing
- Win detection across all 8 possible combinations (rows, columns, diagonals)
- Draw detection
- Play-again loop to start a new round without restarting the program
- AI opponent with priority-based decision making:
  1. Takes a winning move if one is available
  2. Blocks the player's winning move if it can't win itself
  3. Falls back to a random valid move if neither applies

## Technologies Used

- Python (core language, no external libraries beyond the standard `random` module)

## How It Works

The board is represented as a list of 9 positions. Each turn, the game checks whether the current player is human or AI:

- **Human turns** prompt for input (1-9), validated for type, range, and square availability before being accepted.
- **AI turns** run two scouting passes over the board — one testing the AI's own potential winning moves, one testing the human's potential winning moves — before falling back to a random empty square if neither a win nor a block is available.

Win checking works by comparing all three positions in each of the 8 possible winning combinations (3 rows, 3 columns, 2 diagonals) against each other.

## Running the Game
  
  Python main.py

