import streamlit as st
from collections import deque
import heapq

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Maze Game", layout="centered")

# ---------------- MAZE ----------------
maze = [
    ['S','0','0','0'],
    ['0','1','1','0'],
    ['0','0','0','0'],
    ['0','1','0','G']
]

ROWS, COLS = len(maze), len(maze[0])

MOVES = {
    "Up": (-1, 0),
    "Down": (1, 0),
    "Left": (0, -1),
    "Right": (0, 1)
}

# ---------------- UTILITY ----------------
def find_pos(symbol):
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == symbol:
                return (i, j)

def valid(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS and maze[x][y] != '1'

# ---------------- GAME STATE ----------------
if "player" not in st.session_state:
    st.session_state.player = find_pos('S')
    st.session_state.moves = 0
    st.session_state.path = []

# ---------------- BFS ----------------
def bfs():
    start, goal = find_pos('S'), find_pos('G')
    q = deque([(start, [start])])
    visited = {start}
    while q:
        node, path = q.popleft()
        if node == goal:
            return path
        for dx, dy in MOVES.values():
            nx, ny = node[0]+dx, node[1]+dy
            if valid(nx, ny) and (nx, ny) not in visited:
                visited.add((nx, ny))
                q.append(((nx, ny), path+[(nx, ny)]))

# ---------------- DFS ----------------
def dfs():
    start, goal = find_pos('S'), find_pos('G')
    stack = [(start, [start])]
    visited = set()
    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for dx, dy in MOVES.values():
                nx, ny = node[0]+dx, node[1]+dy
                if valid(nx, ny):
                    stack.append(((nx, ny), path+[(nx, ny)]))

# ---------------- A* ----------------
def manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar():
    start, goal = find_pos('S'), find_pos('G')
    pq = [(0, start, [start])]
    visited = set()
    while pq:
        _, node, path = heapq.heappop(pq)
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for dx, dy in MOVES.values():
                nx, ny = node[0]+dx, node[1]+dy
                if valid(nx, ny):
                    g = len(path)
                    h = manhattan((nx, ny), goal)
                    heapq.heappush(pq, (g+h, (nx, ny), path+[(nx, ny)]))

# ---------------- DRAW GRID ----------------
def draw(path=None):
    for i in range(ROWS):
        cols = st.columns(COLS)
        for j in range(COLS):

            cell = (i, j)
            if cell == st.session_state.player:
                color = "#f1c40f"     # player
            elif path and cell in path:
                color = "#2ecc71"     # AI path
            elif maze[i][j] == '1':
                color = "#2c2c2c"
            elif maze[i][j] == 'S':
                color = "#3498db"
            elif maze[i][j] == 'G':
                color = "#e74c3c"
            else:
                color = "#ecf0f1"

            cols[j].markdown(
                f"<div style='height:60px;width:60px;background:{color};border-radius:6px'></div>",
                unsafe_allow_html=True
            )

# ---------------- UI ----------------
st.title("🎮 AI Maze Game + Solver")

mode = st.radio("Mode", ["🎮 Play Game", "🤖 AI Solver"])

# ---------------- GAME MODE ----------------
if mode == "🎮 Play Game":
    st.subheader("Player Controls")

    cols = st.columns(4)
    for idx, key in enumerate(MOVES):
        if cols[idx].button(key):
            dx, dy = MOVES[key]
            x, y = st.session_state.player
            nx, ny = x+dx, y+dy
            if valid(nx, ny):
                st.session_state.player = (nx, ny)
                st.session_state.moves += 1

    draw()

    st.info(f"Moves: {st.session_state.moves}")

    if st.session_state.player == find_pos('G'):
        st.success("🏆 You reached the goal!")

    if st.button("Restart Game"):
        st.session_state.player = find_pos('S')
        st.session_state.moves = 0

# ---------------- AI MODE ----------------
else:
    algo = st.selectbox("Select AI Algorithm", ["BFS", "DFS", "A*"])

    if algo == "BFS":
        ai_path = bfs()
    elif algo == "DFS":
        ai_path = dfs()
    else:
        ai_path = astar()

    draw(ai_path)
    st.code(ai_path)
