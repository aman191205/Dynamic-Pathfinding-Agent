# AI Pathfinder – Informed Search Visualization

## Overview

AI Pathfinder is a visual pathfinding project built using **Python** and **Pygame**.  
It demonstrates how different uninformed search algorithms explore a grid to find a path from a **Start (S)** node to a **Target (T)** node while avoiding obstacles.

This project visually shows how each algorithm expands nodes, evaluates heuristics, manages its frontier using a priority queue, and determines the optimal (or near-optimal) path.

---

## Implemented Algorithms

- **A* (A-Star Search)**
- **Greedy Best-First Search (GBFS)**

---

## Features

- Visualization of frontier nodes  
- Visualization of explored nodes  
- Final path highlighting  
- Dynamic goal repositioning  
- Random obstacle map generation  
- Real-time performance metrics:
  - Nodes visited
  - Path cost
  - Execution time (ms)
- Interactive keyboard controls  
- Mouse-based obstacle placement  

---

## Technologies Used

- **Python 3.12**
- **Pygame**

---

## Installation and Setup

### Important Python Version Note

This project requires **Python 3.12**.

Pygame may not work properly with **Python 3.14**, so make sure you are using Python 3.12 before installing dependencies.

You can check your Python version with:

```bash
py --version
```

## Install Python 3.12

If needed, install Python 3.12 from:  
[https://www.python.org/downloads/release/python-3120/](https://www.python.org/downloads/release/python-3120/)


## Install Dependencies and run the project

**Install Pygame using Python 3.12:**

```bash
py -3.12 -m pip install pygame
```

**Verify installation:**
```bash
py -3.12 -m pip show pygame
```

**Run the project using Python 3.12:**
```bash
py -3.12 "C:\Users\aman1\OneDrive\Documents\python codes\Dynamic-Pathfinding-Agent\main.py"
```
## How It Works

1. Generate the grid.  
2. The Start node is automatically placed at the top-left corner.  
3. The Goal node is automatically placed at the bottom-right corner.  
4. Add walls/obstacles using left mouse click.  
5. Remove walls using right mouse click.  
6. Choose an algorithm (`1` for A*, `2` for GBFS).  
7. Choose a heuristic (`M` for Manhattan, `E` for Euclidean).  
8. Press `G` to enable Goal Move mode, then click on a new cell to change the Goal position.  
9. Press `SPACE` to start the visualization and watch the algorithm find the path.
