import tkinter as tk
import random

maze = [
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 0, 1, 0, 1, 1, 0, 0, 1, 1],
    [1, 1, 1, 1, 0, 1, 1, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 1, 1, 0, 1],
    [1, 1, 1, 0, 0, 1, 0, 1, 1, 1],
    [0, 0, 1, 1, 1, 0, 1, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 1, 0, 0, 0, 1, 1, 1],
    [1, 1, 1, 0, 1, 1, 1, 0, 0, 1]
]

N = len(maze)
cell_size = 20
solutions = []
steps_tried = 0

class MazeSolver:
    def __init__(self, master):
        self.master = master
        self.frame = tk.Frame(master)
        self.frame.pack()

        # Scrollable canvas
        self.canvas = tk.Canvas(self.frame)
        self.scrollbar = tk.Scrollbar(self.frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.solve_button = tk.Button(master, text="Solve and Show All Paths", command=self.start_solving)
        self.solve_button.pack()
        self.stats_label = tk.Label(master, text="Solutions: 0 | Steps: 0")
        self.stats_label.pack()

    def start_solving(self):
        global steps_tried, solutions
        steps_tried = 0
        solutions = []
        visited = [[0] * N for _ in range(N)]
        self.find_all_paths(0, 0, visited, [])
        self.stats_label.config(text=f"Solutions: {len(solutions)} | Steps: {steps_tried}")
        self.display_solutions()

    def find_all_paths(self, x, y, visited, path):
        global steps_tried, solutions
        steps_tried += 1

        if x == N - 1 and y == N - 1 and maze[x][y] == 1:
            solutions.append(path + [(x, y)])
            return

        if not self.is_safe(x, y, visited):
            return

        visited[x][y] = 1
        path.append((x, y))

        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            self.find_all_paths(x + dx, y + dy, visited, path.copy())

        visited[x][y] = 0

    def is_safe(self, x, y, visited):
        return 0 <= x < N and 0 <= y < N and maze[x][y] == 1 and not visited[x][y]

    def display_solutions(self):
        for idx, path in enumerate(solutions):
            frame = tk.Frame(self.scrollable_frame)
            frame.pack(pady=5)
            label = tk.Label(frame, text=f"Path #{idx+1} - Steps: {len(path)}")
            label.pack()
            canvas = tk.Canvas(frame, width=N*cell_size, height=N*cell_size)
            canvas.pack()

            for i in range(N):
                for j in range(N):
                    color = "white" if maze[i][j] == 1 else "black"
                    x0 = j * cell_size
                    y0 = i * cell_size
                    x1 = x0 + cell_size
                    y1 = y0 + cell_size
                    canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="gray")

            path_color = "#%06x" % random.randint(0x111111, 0xAAAAAA)
            for x, y in path:
                x0 = y * cell_size
                y0 = x * cell_size
                x1 = x0 + cell_size
                y1 = y0 + cell_size
                canvas.create_rectangle(x0, y0, x1, y1, fill=path_color)

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Maze Solver - Separate Grids for All Paths")
    app = MazeSolver(root)
    root.mainloop()
