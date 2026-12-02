print("Welcome to Tic-Tac-Toe!")


WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]

# win_lines = [
#     (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
#     (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
#     (0, 4, 8), (2, 4, 6),              # diagonals
# ]

print("Winning lines ready!")


class Board:
    def __init__(self):
        self.cells = [" "] * 9

    def display(self):
        b = self.cells
        print()
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]} ")

    def place(self, position: int, mark: str) -> bool:
        if not 1 <= position <= 9:
            raise ValueError("Position must be between 1 and 9.")
        i = position - 1
        if self.cells[i] != " ":
            return False
        self.cells[i] = mark
        return True

    def check_winner(self, mark: str) -> bool:
        return any(all(self.cells[i] == mark for i in line) for line in WIN_LINES)

    def check_draw(self) -> bool:
        return all(c != " " for c in self.cells)



class Player:
    def __init__(self, mark: str):
        self.mark = mark
        self.name = input(f"Player selecting {mark}, enter your name: ").strip() or f"Player {mark}"

    @staticmethod
    def ask_replay() -> bool:
        while True:
            ans = input("Play again? (y/n): ").strip().lower()
            if ans in ("y", "n"):
                return ans == "y"
            print("Please enter 'y' or 'n'.")


# class Player:
#     def __init__(self, mark: str):
#         self.mark = mark
#         self.name = input(f"Player selecting {mark}, enter your name: ").strip() or f"Player {mark}"



# p1 = Player("X")
# p2 = Player("O")
# print(f"{p1.name} is {p1.mark} | {p2.name} is {p2.mark}")


class Game:
    def __init__(self):
        self.board = Board()
        self.p1 = Player("X")
        self.p2 = Player("O")
        self.current = self.p1

    def _ask_position(self) -> int:
        while True:
            raw = input(f"{self.current.name} ({self.current.mark}), choose a position (1-9): ").strip()
            if raw.isdigit() and 1 <= int(raw) <= 9:
                return int(raw)
            print("Please enter a number from 1 to 9.")


    def play(self):
        self.board = Board()
        self.current = self.p1
        while True:
            self.board.display()
            pos = self._ask_position()
            if not self.board.place(pos, self.current.mark):
                print("That position is already taken.")
                continue

            if self.board.check_winner(self.current.mark):
                self.board.display()
                print(f"{self.current.name} ({self.current.mark}) wins! 🏆")
                break
            if self.board.check_draw():
                self.board.display()
                print("It's a draw! 🤝")
                break

            self.current = self.p2 if self.current == self.p1 else self.p1

    
    def play_many(self):
        while True:
            self.play()
            if not Player.ask_replay():
                print("Thanks for playing Tic-Tac-Toe! 👋")
                break


Game().play_many()            
# Game().play()

    # def play(self):
    #     self.board = Board()
    #     self.current = self.p1
    #     while True:
    #         self.board.display()
    #         pos = self._ask_position()
    #         if not self.board.place(pos, self.current.mark):
    #             print("That position is already taken.")
    #             continue
    #         break
    # def play(self):
    #     self.board = Board()
    #     self.current = self.p1
    #     while True:
    #         self.board.display()
    #         break



# class Game:
#     def __init__(self):
#         self.board = Board()
#         self.p1 = Player("X")
#         self.p2 = Player("O")
#         self.current = self.p1

# print("Game skeleton defined.")



# board = Board()
# ok1 = board.place(5, "X")
# ok2 = board.place(5, "X")
# board.display()
# print("First place ok?", ok1)
# print("Second place ok?", ok2)


# # Create guide board
# guide = Board()
# guide.cells = [str(i) for i in range(1, 10)]
# print("Positions guide:")
# guide.display()

# class Board:
#     def __init__(self):
#         self.cells = [" "] * 9

#     def display(self):
#         b = self.cells
#         print()
#         print(f" {b[0]} | {b[1]} | {b[2]} ")
#         print("---+---+---")
#         print(f" {b[3]} | {b[4]} | {b[5]} ")
#         print("---+---+---")
#         print(f" {b[6]} | {b[7]} | {b[8]} ")

# board = Board()
# board.cells[0] = "X"
# board.cells[1] = "O"
# board.cells[2] = "X"
# board.cells[4] = "X"
# board.cells[6] = "O"
# board.cells[8] = "O"
# board.display()

























