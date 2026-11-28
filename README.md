# Wonderland-Project
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/a2b6b9de-d0b8-42ff-b895-49825918f882" />

## About the Project

Alice's AI Wonderland is an interactive maze adventure game inspired by Alice in Wonderland. The project combines game development with Artificial Intelligence search algorithms to help Alice navigate through different magical levels.

Players can explore mazes, collect items, complete quests, and use different AI algorithms to find paths through the game.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## AI Algorithms

The project implements three search algorithms:

- **Breadth-First Search (BFS):** Explores the maze level by level to find the shortest path.
- **Depth-First Search (DFS):** Explores deeper paths before backtracking.
- **A* Search:** Uses a heuristic to guide the search towards the goal.

## Features

- Interactive maze adventure with multiple levels.
- Four themed locations inspired by Alice in Wonderland.
- Keyboard controls using arrow keys and WASD.
- Collectible items including keys, mushrooms, and cakes.
- Characters and quests throughout the game.
- Score and inventory system.
- BFS, DFS, and A* algorithm integration.
- Flask backend for processing search requests.

## Project Structure

```text
Alices-AI-Wonderland/
│
├── app.py
├── algorithms.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── game.js
│   └── style.css
│
└── README.md
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone (https://github.com/Sumaiyya232/Wonderland-Project.git)
   ```

2. Open the project folder:

   ```bash
   cd "wonderland project"
   ```

3. Install Flask:

   ```bash
   pip install flask
   ```

## How to Run

Run the following command in your terminal:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Start exploring the Wonderland!

## Project Information

Developed as an academic project to explore Artificial Intelligence search algorithms through an interactive game environment.
