class TicTacToe:
    def __init__(self):
        self.board = [" " for _ in range(9)]
        self.current_player = "X"

    def display_board(self):
        print(f"\n {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("-----------")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("-----------")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} \n")

    def place_marker(self, position):
        if 0 <= position <= 8 and self.board[position] == " ":
            self.board[position] = self.current_player
            self.current_player = "O" if self.current_player == "X" else "X"
            return True
        return False

    def check_winner_and_show_screen(self):
        winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for combo in winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != " ":
                winner = self.board[combo[0]]
                print(f"MATCH TERMINATED: PLAYER {winner} HAS WON")
                return True
        if " " not in self.board:
            print("MATCH TERMINATED: STALEMATE DRAW DETECTED")
            return True
        return False

if __name__ == "__main__":
    engine = TicTacToe()
    engine.board[0] = "X"
    engine.board[4] = "X"
    engine.board[8] = "X"
    engine.check_winner_and_show_screen()