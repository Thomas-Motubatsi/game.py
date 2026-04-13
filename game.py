import random

class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.human = 'X'
        self.ai = 'O'
    
    def print_board(self):
        """Display the current game board"""
        print('\n')
        for i in range(3):
            print(f' {self.board[i*3]} | {self.board[i*3+1]} | {self.board[i*3+2]} ')
            if i < 2:
                print('-----------')
        print('\n')
    
    def print_board_nums(self):
        """Show available positions (1-9)"""
        print('\nPosition numbers:')
        for i in range(3):
            print(f' {i*3+1} | {i*3+2} | {i*3+3} ')
            if i < 2:
                print('-----------')
        print()
    
    def is_winner(self, player):
        """Check if the given player has won"""
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
            [0, 4, 8], [2, 4, 6]              # diagonals
        ]
        for combo in win_combinations:
            if all(self.board[i] == player for i in combo):
                return True
        return False
    
    def is_board_full(self):
        """Check if the board is full"""
        return ' ' not in self.board
    
    def get_available_moves(self):
        """Return list of available positions"""
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def ai_move(self):
        """AI makes a strategic move"""
        available = self.get_available_moves()
        
        # Check if AI can win
        for move in available:
            self.board[move] = self.ai
            if self.is_winner(self.ai):
                return
            self.board[move] = ' '
        
        # Check if human can win and block
        for move in available:
            self.board[move] = self.human
            if self.is_winner(self.human):
                self.board[move] = self.ai
                return
            self.board[move] = ' '
        
        # Take center if available
        if 4 in available:
            self.board[4] = self.ai
            return
        
        # Take a corner
        corners = [0, 2, 6, 8]
        corner_moves = [m for m in corners if m in available]
        if corner_moves:
            self.board[random.choice(corner_moves)] = self.ai
            return
        
        # Take any available space
        self.board[random.choice(available)] = self.ai
    
    def human_move(self):
        """Get human player's move"""
        while True:
            try:
                position = int(input("Enter position (1-9): ")) - 1
                if position < 0 or position > 8:
                    print("Please enter a number between 1 and 9!")
                    continue
                if self.board[position] != ' ':
                    print("That position is already taken!")
                    continue
                self.board[position] = self.human
                break
            except ValueError:
                print("Please enter a valid number!")
    
    def play(self):
        """Main game loop"""
        print("=" * 30)
        print("   Welcome to Tic Tac Toe!")
        print("=" * 30)
        print(f"\nYou are {self.human}, AI is {self.ai}")
        self.print_board_nums()
        
        while True:
            # Human move
            self.print_board()
            print("Your turn!")
            self.human_move()
            
            if self.is_winner(self.human):
                self.print_board()
                print("🎉 You won! Congratulations!")
                break
            
            if self.is_board_full():
                self.print_board()
                print("It's a draw!")
                break
            
            # AI move
            print("AI is thinking...")
            self.ai_move()
            
            if self.is_winner(self.ai):
                self.print_board()
                print("AI won! Better luck next time.")
                break
            
            if self.is_board_full():
                self.print_board()
                print("It's a draw!")
                break


if __name__ == "__main__":
    while True:
        game = TicTacToe()
        game.play()
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye!")
            break
