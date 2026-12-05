print("Welcome to Connect 4!")

# Board size and symbol
ROWS, COLS = 6, 7
EMPTY = "."

# Directions for scanning 4-in-a-row
DIRECTIONS = [
    (0, 1),   # right
    (1, 0),   # down
    (1, 1),   # down-right
    (1, -1),  # down-left
]

class Board:
    def __init__(self):
        self.grid = [[EMPTY] * COLS for _ in range(ROWS)]

    def display(self):
        print()
        for ri, row in enumerate(self.grid):
            print(" | ".join(row))
            if ri < ROWS - 1:
                print("-" * (4 * COLS - 3))
        print("Columns guide:")
        print("   ".join(str(i + 1) for i in range(COLS)))

    def place(self, col: int, mark: str) -> bool:
        if not isinstance(col, int) or not (1 <= col <= COLS):
            return False
        c = col - 1
        for r in range(ROWS - 1, -1, -1):
            if self.grid[r][c] == EMPTY:
                self.grid[r][c] = mark
                return True
        return False

    def check_winner(self, mark: str) -> bool:
        def in_bounds(r, c):
            return 0 <= r < ROWS and 0 <= c < COLS

        for r in range(ROWS):
            for c in range(COLS):
                if self.grid[r][c] != mark:
                    continue
                for dr, dc in DIRECTIONS:
                    ok = True
                    for k in range(1, 4):
                        rr, cc = r + dr * k, c + dc * k
                        if not in_bounds(rr, cc) or self.grid[rr][cc] != mark:
                            ok = False
                            break
                    if ok:
                        return True
        return False

    def check_draw(self) -> bool:
        return all(self.grid[0][c] != EMPTY for c in range(COLS))


class Player:
    def __init__(self, mark: str):
        self.mark = mark
        self.name = input(f"Player selecting {mark}, enter your name: ").strip() or f"Player {mark}"

    def ask_replay(self) -> bool:
        while True:
            ans = input("Play again? (y/n): ").strip().lower()
            if ans in ("y", "n"):
                return ans == "y"
            print("Please enter 'y' or 'n'.")


class Game:
    def __init__(self):
        self.board = Board()
        self.p1 = Player("🔴")
        self.p2 = Player("🟡")
        self.current = self.p1

    def _ask_column(self) -> int:
        while True:
            raw = input(f"{self.current.name} ({self.current.mark}), choose a column (1-7): ").strip()
            if raw.isdigit() and 1 <= int(raw) <= 7:
                return int(raw)
            print("Please enter a number from 1 to 7.")

    def play(self):
        self.board = Board()
        self.current = self.p1
        while True:
            self.board.display()
            col = self._ask_column()
            if not self.board.place(col, self.current.mark):
                print("That column is already full.")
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
            if not self.current.ask_replay():
                print("Thanks for playing Connect 4! 👋")
                break

# Now run the replayable loop
Game().play_many()














# print("Game skeleton defined.")




# p1 = Player("🔴")
# p2 = Player("🟡")
# print(f"{p1.name} is {p1.mark} | {p2.name} is {p2.mark}")


# board = Board()
# ok1 = board.place(4, "X")
# ok2 = board.place(4, "X")
# board.display()
# print("First drop ok?", ok1)
# print("Second drop ok?", ok2)



# board = Board()
# board.display()
# print("   ".join(str(i + 1) for i in range(COLS)))




# print("Welcome to Connect 4!")


# ROWS, COLS = 6, 7
# EMPTY = "."

# class Board:
#     def __init__(self):
#         self.grid = [[EMPTY] * COLS for _ in range(ROWS)]

#     def display(self):
#         print()
#         for ri in range(ROWS):
#             print(" | ".join(["."] * COLS))
#             if ri < ROWS - 1:
#                 print("-" * (4 * COLS - 3))

# Board().display()



# class Board:
#     def __init__(self):
#         self.grid = [[EMPTY] * COLS for _ in range(ROWS)]

#     def display(self):
#         print()
#         for ri, row in enumerate(self.grid):
#             print(" | ".join(row))
#             if ri < ROWS - 1:
#                 print("-" * (4 * COLS - 3))

# board = Board()
# board.grid[5][3] = "X"
# board.grid[5][6] = "O"
# board.display()




































