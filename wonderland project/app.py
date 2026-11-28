from flask import Flask, render_template, request, jsonify
from algorithms import bfs, dfs, astar

app = Flask(__name__)
# This opens your main HTML game page.
@app.route("/")
def home():
    return render_template("index.html")


# This route receives data from game.js.
# It runs BFS, DFS, or A* in Python.
@app.route("/search", methods=["POST"])
def search():
    try:
        data = request.get_json()

        # If no data comes from JavaScript.
        if not data:
            return jsonify({
                "path": [],
                "explored": [],
                "algorithm": "Error",
                "message": "No data received from JavaScript."
            }), 400

        maze = data.get("maze")
        start = data.get("start")
        goal = data.get("goal")
        algorithm = data.get("algorithm")

        # Basic checking so the app does not crash.
        if maze is None or start is None or goal is None or algorithm is None:
            return jsonify({
                "path": [],
                "explored": [],
                "algorithm": "Error",
                "message": "Missing maze, start, goal, or algorithm."
            }), 400

        # Convert JS list [row, col] into Python tuple (row, col).
        start = tuple(start)
        goal = tuple(goal)

        # Choose the algorithm.
        if algorithm == "bfs":
            result = bfs(start, goal, maze)

        elif algorithm == "dfs":
            result = dfs(start, goal, maze)

        elif algorithm == "astar":
            result = astar(start, goal, maze)

        else:
            result = {
                "path": [],
                "explored": [],
                "algorithm": "Unknown",
                "message": "Invalid algorithm selected."
            }

        return jsonify(result)

    except Exception as e:
        # This catches errors and sends them to the browser instead of crashing.
        return jsonify({
            "path": [],
            "explored": [],
            "algorithm": "Server Error",
            "message": str(e)
        }), 500


# Small test route.
# Open http://127.0.0.1:5000/test to check Flask is working.
@app.route("/test")
def test():
    return jsonify({
        "status": "working",
        "message": "Flask backend is connected."
    })


if __name__ == "__main__":
    app.run(debug=True)