import streamlit as st
from collections import deque
import heapq
import random
GOAL_STATE = ((1,2,3),
              (4,5,6),
              (7,8,0))

MOVES = {
    "⬆️": (-1, 0),
    "⬇️": (1, 0),
    "⬅️": (0, -1),
    "➡️": (0, 1)
}

# ---------- CORE LOGIC ----------

def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def swap(state, x1, y1, x2, y2):
    s = [list(row) for row in state]
    s[x1][y1], s[x2][y2] = s[x2][y2], s[x1][y1]
    return tuple(tuple(row) for row in s)

def get_neighbors(state):
    x, y = find_zero(state)
    neighbors = []
    for dx, dy in MOVES.values():
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            neighbors.append(swap(state, x, y, nx, ny))
    return neighbors

def heuristic(state):
    h = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                gx, gy = divmod(val - 1, 3)
                h += abs(i - gx) + abs(j - gy)
    return h

def astar(start):
    pq = [(heuristic(start), 0, start, [])]
    visited = set()

    while pq:
        _, g, state, path = heapq.heappop(pq)
        if state == GOAL_STATE:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)
        for n in get_neighbors(state):
            heapq.heappush(pq, (g + 1 + heuristic(n), g + 1, n, path + [state]))

def is_solvable(state):
    nums = [n for row in state for n in row if n != 0]
    inv = 0
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] > nums[j]:
                inv += 1
    return inv % 2 == 0

def shuffle_board():
    state = GOAL_STATE
    for _ in range(30):
        state = random.choice(get_neighbors(state))
    return state

# ---------- STREAMLIT UI ----------

st.set_page_config(page_title="8 Puzzle AI Game", layout="centered")
st.title("🧩 8-Puzzle Gaming App (AI Powered)")

if "board" not in st.session_state:
    st.session_state.board = shuffle_board()
    st.session_state.moves = 0

board = st.session_state.board

# Display board
for row in board:
    cols = st.columns(3)
    for i, val in enumerate(row):
        cols[i].button(" " if val == 0 else str(val), disabled=True)

st.markdown(f"### Moves: {st.session_state.moves}")

# Player controls
st.subheader("🎮 Player Move")
cols = st.columns(4)
for i, move in enumerate(MOVES):
    if cols[i].button(move):
        x, y = find_zero(board)
        dx, dy = MOVES[move]
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            st.session_state.board = swap(board, x, y, nx, ny)
            st.session_state.moves += 1
            st.rerun()
        else:
            st.warning("Invalid move")

# AI Solve
st.subheader("🤖 AI Solver")
if st.button("Solve using A*"):
    if not is_solvable(board):
        st.error("This puzzle is NOT solvable")
    else:
        solution = astar(board)
        st.session_state.board = GOAL_STATE
        st.session_state.moves += len(solution) - 1
        st.rerun()

# Reset
if st.button("🔄 Reset Game"):
    st.session_state.board = shuffle_board()
    st.session_state.moves = 0
    st.rerun()
