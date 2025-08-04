#!/usr/bin/env python3
"""
2048 Game Implementation in Python
A console-based version of the popular 2048 puzzle game.
"""

import random
import os
import sys

class Game2048:
    def __init__(self):
        self.size = 4
        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]
        self.score = 0
        self.won = False
        self.lost = False
        
        # Add two initial tiles
        self.add_random_tile()
        self.add_random_tile()
    
    def add_random_tile(self):
        """Add a random tile (2 or 4) to an empty cell"""
        empty_cells = [(i, j) for i in range(self.size) for j in range(self.size) if self.board[i][j] == 0]
        
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.board[i][j] = 2 if random.random() < 0.9 else 4
    
    def display_board(self):
        """Display the current game board with nice formatting"""
        os.system('clear' if os.name == 'posix' else 'cls')
        
        print("=" * 50)
        print(f"2048 GAME - Score: {self.score}")
        print("=" * 50)
        print()
        
        # Top border
        print("┌" + "─" * 8 + "┬" + "─" * 8 + "┬" + "─" * 8 + "┬" + "─" * 8 + "┐")
        
        for i in range(self.size):
            # Cell contents
            print("│", end="")
            for j in range(self.size):
                value = self.board[i][j]
                if value == 0:
                    print("        ", end="│")
                else:
                    print(f"{value:^8}", end="│")
            print()
            
            # Horizontal separator (except for last row)
            if i < self.size - 1:
                print("├" + "─" * 8 + "┼" + "─" * 8 + "┼" + "─" * 8 + "┼" + "─" * 8 + "┤")
        
        # Bottom border
        print("└" + "─" * 8 + "┴" + "─" * 8 + "┴" + "─" * 8 + "┴" + "─" * 8 + "┘")
        print()
        
        if self.won:
            print("🎉 Congratulations! You reached 2048! 🎉")
            print("You can continue playing to get an even higher score!")
        elif self.lost:
            print("💀 Game Over! No more moves possible.")
        
        print("\nControls:")
        print("W/↑: Move Up    S/↓: Move Down")
        print("A/←: Move Left  D/→: Move Right")
        print("Q: Quit Game")
        print()
    
    def compress_row(self, row):
        """Compress a row by moving all non-zero elements to the left"""
        compressed = [num for num in row if num != 0]
        compressed += [0] * (self.size - len(compressed))
        return compressed
    
    def merge_row(self, row):
        """Merge adjacent identical numbers in a row"""
        for i in range(self.size - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                row[i + 1] = 0
                self.score += row[i]
                
                # Check win condition
                if row[i] == 2048 and not self.won:
                    self.won = True
        
        return row
    
    def move_left(self):
        """Move all tiles to the left"""
        moved = False
        new_board = []
        
        for i in range(self.size):
            row = self.board[i][:]
            compressed = self.compress_row(row)
            merged = self.merge_row(compressed)
            final_row = self.compress_row(merged)
            
            new_board.append(final_row)
            
            if final_row != self.board[i]:
                moved = True
        
        self.board = new_board
        return moved
    
    def move_right(self):
        """Move all tiles to the right"""
        moved = False
        new_board = []
        
        for i in range(self.size):
            row = self.board[i][:]
            reversed_row = row[::-1]
            compressed = self.compress_row(reversed_row)
            merged = self.merge_row(compressed)
            final_row = self.compress_row(merged)
            final_row = final_row[::-1]
            
            new_board.append(final_row)
            
            if final_row != self.board[i]:
                moved = True
        
        self.board = new_board
        return moved
    
    def move_up(self):
        """Move all tiles up"""
        moved = False
        
        # Transpose, move left, transpose back
        self.transpose()
        moved = self.move_left()
        self.transpose()
        
        return moved
    
    def move_down(self):
        """Move all tiles down"""
        moved = False
        
        # Transpose, move right, transpose back
        self.transpose()
        moved = self.move_right()
        self.transpose()
        
        return moved
    
    def transpose(self):
        """Transpose the board matrix"""
        self.board = [[self.board[j][i] for j in range(self.size)] for i in range(self.size)]
    
    def can_move(self):
        """Check if any moves are possible"""
        # Check for empty cells
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == 0:
                    return True
        
        # Check for possible merges
        for i in range(self.size):
            for j in range(self.size):
                current = self.board[i][j]
                
                # Check right neighbor
                if j < self.size - 1 and self.board[i][j + 1] == current:
                    return True
                
                # Check bottom neighbor
                if i < self.size - 1 and self.board[i + 1][j] == current:
                    return True
        
        return False
    
    def get_user_input(self):
        """Get and validate user input"""
        while True:
            try:
                move = input("Enter your move: ").lower().strip()
                
                if move in ['q', 'quit', 'exit']:
                    return 'q'
                elif move in ['w', 'up', '↑']:
                    return 'w'
                elif move in ['s', 'down', '↓']:
                    return 's'
                elif move in ['a', 'left', '←']:
                    return 'a'
                elif move in ['d', 'right', '→']:
                    return 'd'
                else:
                    print("Invalid input! Please use W/A/S/D or Q to quit.")
                    continue
                    
            except (EOFError, KeyboardInterrupt):
                return 'q'
    
    def play(self):
        """Main game loop"""
        print("Welcome to 2048!")
        print("Combine tiles with the same numbers to reach 2048!")
        input("Press Enter to start...")
        
        while True:
            self.display_board()
            
            if self.lost:
                play_again = input("Would you like to play again? (y/n): ").lower().strip()
                if play_again.startswith('y'):
                    self.__init__()  # Reset the game
                    continue
                else:
                    break
            
            move = self.get_user_input()
            
            if move == 'q':
                print("Thanks for playing!")
                break
            
            moved = False
            
            if move == 'w':
                moved = self.move_up()
            elif move == 's':
                moved = self.move_down()
            elif move == 'a':
                moved = self.move_left()
            elif move == 'd':
                moved = self.move_right()
            
            if moved:
                self.add_random_tile()
                
                if not self.can_move():
                    self.lost = True
            else:
                print("Invalid move! No tiles moved.")
                input("Press Enter to continue...")

def main():
    """Main function to start the game"""
    game = Game2048()
    game.play()

if __name__ == "__main__":
    main()