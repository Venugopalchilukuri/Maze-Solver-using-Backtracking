# Python Maze Solver Using Backtracking

A Python-based graphical GUI application that uses the **Backtracking** algorithm to find and visualize **all possible paths** from the start to the end of a given maze.

## Features Let
* **Algorithm**: Depth-First Search (DFS) with backtracking to exhaustively find all unique valid paths.
* **Graphical Interface**: Built dynamically using `Tkinter` with a scrollable canvas.
* **Path Visualizer**: For each successful solution found, it generates a brand new 10x10 visual grid to show the exact path.
* **Stats Tracker**: Displays the total number of valid solutions found and the total number of algorithmic steps/recursive calls taken to compute them.

## Prerequisites
* Python 3.x installed on your operating system.
* Built-in `tkinter` library (pre-installed with most standard Python distributions).

## How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com/Venugopalchilukuri/Maze-Solver-using-Backtracking.git
   ```
2. Navigate to the project directory:
   ```bash
   cd Maze-Solver-using-Backtracking
   ```
3. Run the script:
   ```bash
   python maze_solver_all_paths.py
   ```

## Expected Output

When you run the script, a GUI window titled **"Maze Solver - Separate Grids for All Paths"** will appear.

1. **Initial Screen**: You will see a `Solve and Show All Paths` button and a text displaying `Solutions: 0 | Steps: 0`.
2. **Finding Paths**: Upon clicking the button, the script will rapidly calculate all possible solutions to reach the bottom-right corner `(9, 9)` from the top-left corner `(0, 0)`.
3. **Visual Output**: 
   * A scrollable list of visual grids will appear.
   * **White Squares**: Traversable paths (`1`).
   * **Black Squares**: Impassable walls (`0`).
   * **Colored Squares**: The specific path tracked for that solution (rendered in a randomized color).
   * Above each grid, it will display the Path Number and the total steps/length of that specific path.
   * The top stats label will update to show you how many total unique solutions exist for the given maze layout!

## Customizing the Maze
You can customize the maze by editing the `maze` array inside `maze_solver_all_paths.py`:
```python
maze = [
    [1, 0, 1, 1, ...],
    [1, 1, 1, 0, ...], 
    # Add your own 1s (path) and 0s (wall)
]
```
Make sure `maze[0][0]` and the end point are `1` to guarantee a starting path.

📄 License
This project is licensed under the MIT License.

⭐ If you like this project, consider starring the repository on GitHub.
