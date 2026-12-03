import tkinter as tk
import random

N = 5
ORTH = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
CELL, MARGIN = 100, 60


def inb(r, c):
    return 0 <= r < N and 0 <= c < N


def dirs(r, c):
    return ORTH + (DIAG if (r + c) % 2 == 0 else [])


class State:
    def __init__(self):
        self.board = [["." for _ in range(N)] for _ in range(N)]
        for r, c in [(0, 0), (0, 4), (4, 0), (4, 4)]:
            self.board[r][c] = "T"
        self.hand = 20
        self.captured = 0
        self.turn = "G"

    def copy(self):
        s = State.__new__(State)
        s.board = [row[:] for row in self.board]
        s.hand, s.captured, s.turn = self.hand, self.captured, self.turn
        return s

    def moves(self):
        res = []
        if self.turn == "G":
            if self.hand > 0:
                for r in range(N):
                    for c in range(N):
                        if self.board[r][c] == ".":
                            res.append((None, (r, c)))
            else:
                for r in range(N):
                    for c in range(N):
                        if self.board[r][c] == "G":
                            for dr, dc in dirs(r, c):
                                nr, nc = r + dr, c + dc
                                if inb(nr, nc) and self.board[nr][nc] == ".":
                                    res.append(((r, c), (nr, nc)))
        else:
            for r in range(N):
                for c in range(N):
                    if self.board[r][c] == "T":
                        for dr, dc in dirs(r, c):
                            nr, nc = r + dr, c + dc
                            if not inb(nr, nc):
                                continue
                            if self.board[nr][nc] == ".":
                                res.append(((r, c), (nr, nc)))
                            elif self.board[nr][nc] == "G":
                                jr, jc = nr + dr, nc + dc
                                if inb(jr, jc) and self.board[jr][jc] == ".":
                                    res.append(((r, c), (jr, jc)))
        return res

    def apply(self, move):
        s = self.copy()
        frm, to = move
        if s.turn == "G":
            if frm is None:
                s.board[to[0]][to[1]] = "G"
                s.hand -= 1
            else:
                s.board[frm[0]][frm[1]] = "."
                s.board[to[0]][to[1]] = "G"
        else:
            s.board[frm[0]][frm[1]] = "."
            s.board[to[0]][to[1]] = "T"
            if abs(to[0] - frm[0]) == 2 or abs(to[1] - frm[1]) == 2:
                mr, mc = (to[0] + frm[0]) // 2, (to[1] + frm[1]) // 2
                s.board[mr][mc] = "."
                s.captured += 1
        s.turn = "T" if s.turn == "G" else "G"
        return s

    def winner(self):
        if self.captured >= 5:
            return "T"
        if not self.moves():
            return "G" if self.turn == "T" else "T"
        return None


def evaluate(s):
    w = s.winner()
    if w == "G":
        return 10000
    if w == "T":
        return -10000
    s2 = s.copy()
    s2.turn = "T"
    tiger_moves = len(s2.moves())
    return -s.captured * 100 - tiger_moves * 3 + random.random()


def minimax(s, depth, alpha, beta):
    if depth == 0 or s.winner():
        return evaluate(s), None
    moves = s.moves()
    random.shuffle(moves)
    best_move = None
    if s.turn == "G":
        best = -1e9
        for m in moves:
            v, _ = minimax(s.apply(m), depth - 1, alpha, beta)
            if v > best:
                best, best_move = v, m
            alpha = max(alpha, best)
            if alpha >= beta:
                break
    else:
        best = 1e9
        for m in moves:
            v, _ = minimax(s.apply(m), depth - 1, alpha, beta)
            if v < best:
                best, best_move = v, m
            beta = min(beta, best)
            if alpha >= beta:
                break
    return best, best_move


def draw_tiger(cv, x, y):
    cv.create_oval(x - 30, y - 30, x + 30, y + 30, fill="#fff3d6", outline="#d35400", width=2)
    cv.create_oval(x - 28, y - 32, x - 12, y - 16, fill="#e67e22", outline="black", width=2)
    cv.create_oval(x + 12, y - 32, x + 28, y - 16, fill="#e67e22", outline="black", width=2)
    cv.create_oval(x - 24, y - 24, x + 24, y + 24, fill="#f39c12", outline="black", width=2)
    cv.create_oval(x - 20, y - 4, x + 20, y + 22, fill="#fff3d6", outline="")
    for dx in (-1, 1):
        cv.create_line(x + dx * 24, y - 8, x + dx * 14, y - 6, width=3)
        cv.create_line(x + dx * 24, y + 2, x + dx * 15, y + 2, width=3)
        cv.create_line(x + dx * 4, y - 24, x + dx * 6, y - 14, width=3)
    cv.create_line(x, y - 24, x, y - 13, width=3)
    for dx in (-1, 1):
        cv.create_oval(x + dx * 11 - 4, y - 8, x + dx * 11 + 4, y, fill="#2ecc71", outline="black")
        cv.create_oval(x + dx * 11 - 1, y - 6, x + dx * 11 + 1, y - 2, fill="black")
    cv.create_polygon(x - 5, y + 4, x + 5, y + 4, x, y + 11, fill="#c0392b", outline="black")
    cv.create_line(x, y + 11, x, y + 15, width=2)
    cv.create_line(x, y + 15, x - 6, y + 18, width=2)
    cv.create_line(x, y + 15, x + 6, y + 18, width=2)


def draw_goat(cv, x, y):
    for dx in (-1, 1):
        cv.create_arc(x + dx * 18 - 14, y - 44, x + dx * 18 + 14, y - 8,
                      start=0 if dx == 1 else 180, extent=180 if dx == 1 else 180,
                      style="arc", outline="#7f6a4d", width=4)
        cv.create_polygon(x + dx * 20, y - 6, x + dx * 36, y - 8, x + dx * 22, y + 4,
                          fill="#d7ccc8", outline="#555555", width=2)
    cv.create_polygon(x - 16, y - 24, x + 16, y - 24, x + 12, y + 14, x, y + 20, x - 12, y + 14,
                      fill="#ffffff", outline="#555555", width=2)
    for dx in (-1, 1):
        cv.create_oval(x + dx * 8 - 4, y - 10, x + dx * 8 + 4, y - 2, fill="#fdd835", outline="black")
        cv.create_rectangle(x + dx * 8 - 1, y - 9, x + dx * 8 + 1, y - 3, fill="black", outline="")
    cv.create_oval(x - 9, y + 2, x + 9, y + 16, fill="#f8bbd0", outline="#555555")
    cv.create_oval(x - 4, y + 7, x - 2, y + 9, fill="black")
    cv.create_oval(x + 2, y + 7, x + 4, y + 9, fill="black")
    cv.create_polygon(x - 4, y + 16, x + 4, y + 16, x, y + 28, fill="#eeeeee", outline="#555555")


class App:
    def __init__(self, root):
        self.root = root
        root.title("Baghchal - Tigers and Goats")
        self.canvas = tk.Canvas(root, width=CELL * 4 + MARGIN * 2,
                                height=CELL * 4 + MARGIN * 2, bg="#f3e2b3")
        self.canvas.pack()
        self.status = tk.Label(root, text="", font=("Arial", 13))
        self.status.pack(pady=4)
        bar = tk.Frame(root)
        bar.pack(pady=4)
        tk.Button(bar, text="Play Goats vs AI",
                  command=lambda: self.new("G")).pack(side="left", padx=4)
        tk.Button(bar, text="Play Tigers vs AI",
                  command=lambda: self.new("T")).pack(side="left", padx=4)
        tk.Button(bar, text="2 Players",
                  command=lambda: self.new(None)).pack(side="left", padx=4)
        self.canvas.bind("<Button-1>", self.click)
        self.depth = 3
        self.new("G")

    def new(self, human):
        self.state = State()
        self.human = human
        self.selected = None
        self.busy = False
        self.draw()
        self.after_move()

    def xy(self, r, c):
        return MARGIN + c * CELL, MARGIN + r * CELL

    def draw(self):
        cv = self.canvas
        cv.delete("all")
        for r in range(N):
            for c in range(N):
                x, y = self.xy(r, c)
                for dr, dc in dirs(r, c):
                    nr, nc = r + dr, c + dc
                    if inb(nr, nc):
                        x2, y2 = self.xy(nr, nc)
                        cv.create_line(x, y, x2, y2, width=2, fill="#5a3b1a")
        moves = self.state.moves() if not self.state.winner() else []
        if self.selected:
            for f, t in moves:
                if f == self.selected:
                    x, y = self.xy(*t)
                    cv.create_oval(x - 10, y - 10, x + 10, y + 10, fill="#4caf50")
        for r in range(N):
            for c in range(N):
                x, y = self.xy(r, c)
                p = self.state.board[r][c]
                if p == ".":
                    cv.create_oval(x - 5, y - 5, x + 5, y + 5, fill="#5a3b1a")
                elif p == "T":
                    draw_tiger(cv, x, y)
                else:
                    draw_goat(cv, x, y)
                if self.selected == (r, c):
                    cv.create_oval(x - 36, y - 36, x + 36, y + 36,
                                   outline="#2196f3", width=4)
        s = self.state
        w = s.winner()
        if w:
            msg = "Tigers win!" if w == "T" else "Goats win!"
        else:
            who = "Goats" if s.turn == "G" else "Tigers"
            msg = f"{who} to move"
            if s.turn == "G" and s.hand > 0:
                msg += " (place a goat)"
        self.status.config(
            text=f"{msg}   |   Goats in hand: {s.hand}   Captured: {s.captured}/5")

    def is_human_turn(self):
        return self.human is None or self.human == self.state.turn

    def click(self, e):
        s = self.state
        if self.busy or s.winner() or not self.is_human_turn():
            return
        c = round((e.x - MARGIN) / CELL)
        r = round((e.y - MARGIN) / CELL)
        if not inb(r, c):
            return
        x, y = self.xy(r, c)
        if (e.x - x) ** 2 + (e.y - y) ** 2 > 40 ** 2:
            return
        moves = s.moves()
        if s.turn == "G" and s.hand > 0:
            if (None, (r, c)) in moves:
                self.play((None, (r, c)))
            return
        if s.board[r][c] == s.turn:
            self.selected = (r, c)
            self.draw()
        elif self.selected and (self.selected, (r, c)) in moves:
            self.play((self.selected, (r, c)))

    def play(self, move):
        self.state = self.state.apply(move)
        self.selected = None
        self.draw()
        self.after_move()

    def after_move(self):
        if self.state.winner() or self.is_human_turn():
            return
        self.busy = True
        self.status.config(text="Computer is thinking...")
        self.root.after(100, self.ai_move)

    def ai_move(self):
        _, m = minimax(self.state, self.depth, -1e9, 1e9)
        self.busy = False
        if m:
            self.play(m)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()