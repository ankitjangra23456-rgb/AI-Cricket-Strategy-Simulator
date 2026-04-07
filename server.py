import tkinter as tk
import random
import math
import matplotlib.pyplot as plt

# ---------------- FIELD ----------------
fielders = {
    "F1": (100, 100),
    "F2": (300, 80),
    "F3": (500, 150),
    "F4": (150, 400),
    "F5": (450, 400),
    "F6": (300, 450)
}

# ---------------- DISTANCE ----------------
def dist(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

# ---------------- BALL GENERATION ----------------
def generate_ball(shot):
    if shot == "Defensive":
        return (random.randint(250, 350), random.randint(200, 300))
    elif shot == "Drive":
        return (random.randint(300, 500), random.randint(200, 400))
    elif shot == "Lofted":
        return (random.randint(100, 500), random.randint(50, 150))
    else:
        return (random.randint(100, 300), random.randint(50, 200))

# ---------------- BFS ----------------
def bfs_explain(ball):
    log = []
    best = None
    min_d = float('inf')

    for f, pos in fielders.items():
        d = round(dist(pos, ball), 2)
        log.append(f"{f}: distance = {d}")

        if d < min_d:
            min_d = d
            best = f

    return best, "\n".join(log) + f"\n→ BFS selected {best}"

# ---------------- DFS ----------------
def dfs_explain(ball):
    stack = list(fielders.items())[::-1]
    log = []

    best = None
    best_d = float('inf')

    for f, pos in stack:
        d = round(dist(pos, ball), 2)
        log.append(f"{f}: distance = {d}")

        if d < best_d:
            best = f
            best_d = d

    return best, "DFS Order: " + " → ".join([f for f, _ in stack]) + "\n" + "\n".join(log) + f"\n→ DFS selected {best}"

# ---------------- DIJKSTRA ----------------
def dijkstra_explain(ball):
    log = []
    best = None
    min_cost = float('inf')

    for f, pos in fielders.items():
        cost = round(dist(pos, ball), 2)
        log.append(f"{f}: cost = {cost}")

        if cost < min_cost:
            min_cost = cost
            best = f

    return best, "\n".join(log) + f"\n→ Dijkstra selected {best}"

# ---------------- A* ----------------
def astar_explain(ball):
    log = []
    best = None
    best_score = float('inf')

    for f, pos in fielders.items():
        g = dist(pos, ball)
        h = random.randint(5, 20)
        f_score = round(g + h, 2)

        log.append(f"{f}: g={round(g,2)}, h={h}, f={f_score}")

        if f_score < best_score:
            best = f
            best_score = f_score

    return best, "\n".join(log) + f"\n→ A* selected {best}"

# ---------------- HILL CLIMBING ----------------
def hill_explain(ball):
    current = random.choice(list(fielders.keys()))
    log = [f"Start at {current}"]

    current_d = dist(fielders[current], ball)

    for f, pos in fielders.items():
        d = dist(pos, ball)
        log.append(f"Check {f}: {round(d,2)}")

        if d < current_d:
            current = f
            current_d = d
            log.append(f"Move to {f}")

    return current, "\n".join(log) + f"\n→ Hill Climbing selected {current}"

# ---------------- MINIMAX ----------------
def minimax_explain(ball):
    log = []
    best = None
    best_score = -999

    for f, pos in fielders.items():
        d = dist(pos, ball)
        opponent = random.randint(0, 30)
        score = round(100 - d - opponent, 2)

        log.append(f"{f}: score = {score}")

        if score > best_score:
            best = f
            best_score = score

    return best, "\n".join(log) + f"\n→ Minimax selected {best}"

# ---------------- RESULT ----------------
def outcome(ball, fielder):
    d = dist(fielders[fielder], ball)
    if d < 80:
        return "OUT", 0
    elif d < 150:
        return "2 Runs", 2
    elif d < 250:
        return "4 Runs", 4
    else:
        return "6 Runs", 6

# ---------------- GUI ----------------
class CricketSim:
    def __init__(self, root):
        self.root = root
        self.root.title("🏏 AI Cricket Simulator")
        self.root.geometry("1100x750")
        self.root.configure(bg="#0f172a")

        self.shot = tk.StringVar(value="Drive")
        self.bowl = tk.StringVar(value="Fast")

        self.score = 0
        self.wickets = 0

        tk.Label(root, text="AI Cricket Simulator (Explainable AI)",
                 font=("Arial", 18, "bold"),
                 bg="#0f172a", fg="cyan").pack(pady=10)

        frame = tk.Frame(root, bg="#0f172a")
        frame.pack()

        tk.OptionMenu(frame, self.shot, "Defensive", "Drive", "Lofted", "Pull").grid(row=0, column=1)
        tk.OptionMenu(frame, self.bowl, "Fast", "Spin", "Yorker", "Bouncer").grid(row=0, column=3)

        tk.Button(frame, text="Start Over",
                  command=self.play_over,
                  bg="green", fg="white").grid(row=0, column=4)

        self.canvas = tk.Canvas(root, width=600, height=500, bg="green")
        self.canvas.pack()

        self.output = tk.Text(root, height=12, width=130)
        self.output.pack()

        self.draw_field()

    def draw_field(self):
        self.canvas.delete("all")
        self.canvas.create_oval(50, 50, 550, 450, outline="white", width=2)
        self.canvas.create_rectangle(280, 200, 320, 300, fill="brown")

        for f, (x, y) in fielders.items():
            self.canvas.create_oval(x-10, y-10, x+10, y+10, fill="blue")
            self.canvas.create_text(x, y-15, text=f, fill="white")

    def play_over(self):
        self.score = 0
        self.wickets = 0
        self.output.delete(1.0, tk.END)

        for ball_no in range(1, 7):
            self.draw_field()
            ball = generate_ball(self.shot.get())

            self.canvas.create_oval(ball[0]-5, ball[1]-5,
                                    ball[0]+5, ball[1]+5,
                                    fill="red")

            bfs_f, bfs_log = bfs_explain(ball)
            dfs_f, dfs_log = dfs_explain(ball)
            dij_f, dij_log = dijkstra_explain(ball)
            astar_f, astar_log = astar_explain(ball)
            hill_f, hill_log = hill_explain(ball)
            mini_f, mini_log = minimax_explain(ball)

            result, runs = outcome(ball, bfs_f)

            if result == "OUT":
                self.wickets += 1
            else:
                self.score += runs

            # highlight best fielder
            x, y = fielders[bfs_f]
            self.canvas.create_oval(x-15, y-15, x+15, y+15, outline="yellow", width=3)

            # OUTPUT
            self.output.insert(tk.END, f"\n===== BALL {ball_no} =====\n")
            self.output.insert(tk.END, f"Shot: {self.shot.get()} | Bowl: {self.bowl.get()}\n")

            self.output.insert(tk.END, "\n[BFS]\n" + bfs_log + "\n")
            self.output.insert(tk.END, "\n[DFS]\n" + dfs_log + "\n")
            self.output.insert(tk.END, "\n[Dijkstra]\n" + dij_log + "\n")
            self.output.insert(tk.END, "\n[A*]\n" + astar_log + "\n")
            self.output.insert(tk.END, "\n[Hill Climbing]\n" + hill_log + "\n")
            self.output.insert(tk.END, "\n[Minimax]\n" + mini_log + "\n")

            self.output.insert(tk.END, f"\nResult → {result}\n")

            self.root.update()
            self.root.after(800)

        self.output.insert(tk.END, f"\n===== OVER SUMMARY =====\nScore: {self.score}/{self.wickets}\n")

        plt.bar(["Runs"], [self.score])
        plt.title("Over Performance")
        plt.show()


root = tk.Tk()
app = CricketSim(root)
root.mainloop()