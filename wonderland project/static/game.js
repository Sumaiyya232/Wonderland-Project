// This is the maze.
// 1 means wall/block.
// 0 means open path.
let currentMaze = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1]
];

// Alice's starting position in the maze.
let alice = {
    row: 1,
    col: 1
};

// Goal/portal position.
let goal = {
    row: 8,
    col: 8
};

// This function shows the cute message on the screen.
// It does NOT use alert popup.
function showLevelMessage(title, message) {
    let box = document.getElementById("levelMessage");

    // If the message box does not exist, create it automatically.
    if (!box) {
        box = document.createElement("div");
        box.id = "levelMessage";
        document.body.appendChild(box);
    }

    box.innerHTML = `
        <h2>${title}</h2>
        <p>${message}</p>
    `;

    box.style.display = "block";

    setTimeout(() => {
        box.style.display = "none";
    }, 3500);
}

// This function receives explored tiles and final path.
// For now it only logs them, so no popup appears.
function animateSearch(explored, path) {
    console.log("Explored tiles:", explored);
    console.log("Final path:", path);

    // Later you can draw these tiles on the game board.
}

// This function sends maze data to Python Flask.
// Python runs BFS, DFS, or A* and sends back the result.
async function runSearchAlgorithm(algorithmName) {
    const response = await fetch("/search", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            maze: currentMaze,
            start: [alice.row, alice.col],
            goal: [goal.row, goal.col],
            algorithm: algorithmName
        })
    });

    const result = await response.json();

    showLevelMessage(
        `${result.algorithm} Complete!`,
        `Explored ${result.explored.length} tiles. Path length: ${result.path.length}`
    );

    animateSearch(result.explored, result.path);
}