import streamlit as st
import random
import time
import heapq
import copy
from collections import deque

# -----------------------------------------------------------------------------
# 1. SETUP & CONFIG
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Puzzle Hub (TripleGame)",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="expanded",
)

# HIGH CLARITY THEME
# GLASSMORPHISM THEME
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap');
    
    /* Global Reset */
    div.block-container {
        padding-top: 2rem;
        max-width: 900px;
    }

    body {
        font-family: 'Outfit', sans-serif;
        background-color: #0f172a;
        color: #f8fafc;
    }
    
    .stApp {
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(59, 130, 246, 0.15) 0%, transparent 40%),
            radial-gradient(circle at 90% 80%, rgba(244, 63, 94, 0.15) 0%, transparent 40%),
            linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }

    /* Typography */
    h1, h2, h3 {
        font-family: 'Outfit', sans-serif;
        letter-spacing: -0.02em;
    }
    h1 { 
        font-weight: 800;
        text-align: center; 
        background: linear-gradient(135deg, #22d3ee 0%, #e879f9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem !important;
        padding-bottom: 2rem;
        filter: drop-shadow(0 0 12px rgba(34, 211, 238, 0.6));
    }
    h2, h3 {
        font-weight: 700;
        color: #38bdf8 !important; /* Bright Cyan */
        text-shadow: 0 0 12px rgba(56, 189, 248, 0.5);
        margin-bottom: 0.5rem;
    }
    
    /* Cards / Containers */
    .glass-card {
        background: rgba(30, 41, 59, 0.6);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        margin-bottom: 20px;
    }

    /* Streamlit Elements Override */
    
    /* Default Button (Secondary) - Used for Grids/Tiles */
    .stButton > button {
        background: rgba(30, 41, 59, 0.4);
        backdrop-filter: blur(4px);
        color: #38bdf8; /* Bright Cyan for visibility */
        border: 1px solid rgba(56, 189, 248, 0.2);
        border-radius: 8px;
        font-weight: 700;
        font-size: 1.1rem;
        transition: all 0.2s ease;
        text-shadow: 0 0 8px rgba(56, 189, 248, 0.3);
    }
    .stButton > button:hover {
        background: rgba(56, 189, 248, 0.1);
        border-color: #38bdf8;
        color: #ffffff;
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.4);
        transform: scale(1.02);
    }
    
    /* Primary Button (Action Keys) */
    /* Target buttons with specific attribute if possible, but Streamlit structure varies. 
       We rely on the classes injected by type="primary". 
       Usually they have a specific class or we can assume mostly default.
       Actually, Streamlit injects `kind="primary"` in newer versions or classes like `st-type-primary`.
       Let's try targeting the specific data attribute often found.
    */
    .stButton > button[data-testid="baseButton-primary"] {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
        text-shadow: none;
    }
    .stButton > button[data-testid="baseButton-primary"]:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.5);
        transform: translateY(-2px);
    }

    /* Metric styling */
    div[data-testid="stMetricValue"] {
        font-family: 'Outfit';
        font-weight: 700;
        color: #38bdf8;
    }
    div[data-testid="stMetricLabel"] {
        color: #94a3b8;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.9);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(56, 189, 248, 0.2);
    }
    
    /* General Text (Paragraphs) */
    .stMarkdown p {
        color: #e2e8f0 !important;
        font-size: 1.05rem;
        text-shadow: 0 0 2px rgba(255, 255, 255, 0.1);
    }
    
    /* Specific bright text for descriptions if needed, 
       but st.write outputs markdown p. 
       Let's make them slightly brighter/blue-ish to match theme? 
       User asked for "bright". */
    
    /* Info Box */
    .stAlert {
        background-color: rgba(6, 182, 212, 0.15);
        border: 1px solid #06b6d4;
        color: #22d3ee;
    }
    .stAlert p {
        color: #67e8f9 !important; /* Bright cyan/teal for info text */
        font-weight: 700;
        text-shadow: 0 0 5px rgba(103, 232, 249, 0.4);
    }
    
    /* Sidebar Navigation Text */
    section[data-testid="stSidebar"] .stRadio label {
        color: #38bdf8 !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        text-shadow: 0 0 8px rgba(56, 189, 248, 0.4);
    }
    section[data-testid="stSidebar"] p {
        color: #38bdf8 !important;
        font-weight: 600;
        text-shadow: 0 0 5px rgba(56, 189, 248, 0.3);
    }

    /* Input Fields */
    div[data-testid="stNumberInput"] input {
        background-color: rgba(255,255,255,0.05);
        color: white;
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-radius: 6px;
        text-align: center;
        font-weight: bold;
    }
    
    /* Neon Icon Wrapper */
    .neon-icon {
        display: inline-block;
        filter: drop-shadow(0 0 8px rgba(34, 211, 238, 0.8)) brightness(1.2);
        font-size: 1.2em;
        margin-right: 8px;
        animation: pulse-glow 1.5s infinite ease-in-out;
    }
    @keyframes pulse-glow {
        0%, 100% { transform: scale(1); filter: drop-shadow(0 0 8px rgba(34, 211, 238, 0.8)) brightness(1.2); }
        50% { transform: scale(1.15); filter: drop-shadow(0 0 15px rgba(232, 121, 249, 1)) brightness(1.5); }
    }

    /* Alternative 1: Floating Icon (Cleaner, 3D feel) */
    .float-icon {
        display: inline-block;
        filter: drop-shadow(0 5px 15px rgba(0,0,0,0.6));
        animation: float-anim 3s ease-in-out infinite;
    }
    @keyframes float-anim {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-8px); }
    }

    /* Alternative 2: Glitch Icon (Cyberpunk/Gamer feel) */
    .glitch-icon {
        display: inline-block;
        animation: glitch-anim 2.5s infinite;
    }
    @keyframes glitch-anim {
        0% { transform: translate(0); }
        20% { transform: translate(-2px, 2px); filter: drop-shadow(2px -2px 0 #ff00c1); }
        40% { transform: translate(-2px, -2px); filter: drop-shadow(2px 2px 0 #00fff9); }
        60% { transform: translate(2px, 2px); filter: drop-shadow(-2px -2px 0 #ff00c1); }
        80% { transform: translate(2px, -2px); filter: drop-shadow(-2px 2px 0 #00fff9); }
        100% { transform: translate(0); }
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. NAVIGATION
# -----------------------------------------------------------------------------
st.sidebar.markdown("<h2><span class='neon-icon'>🎮</span> Game Select</h2>", unsafe_allow_html=True)
app_mode = st.sidebar.radio("Choose Game:", ["Home", "8-Puzzle", "Sudoku", "Maze Game"])

# -----------------------------------------------------------------------------
# 3. GAME MODULES
# -----------------------------------------------------------------------------

def app_home():
    st.markdown("<h1><span class='neon-icon'>🎮</span> AI Puzzle Hub</h1>", unsafe_allow_html=True)
    st.markdown("### Welcome to TripleGame")
    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("### <span class='neon-icon'>🧩</span> 8-Puzzle", unsafe_allow_html=True)
        st.write("Classic sliding tile logic.")
    with c2:
        st.markdown("### <span class='neon-icon'>🔢</span> Sudoku", unsafe_allow_html=True)
        st.write("Backtracking AI solver.")
    with c3:
        st.markdown("### <span class='neon-icon'>🕸️</span> Maze", unsafe_allow_html=True)
        st.write("Pathfinding algorithms.")
    
    st.info("👈 Choose a game from the sidebar to start!")

# ==========================================
# 8-PUZZLE
# ==========================================
def app_8puzzle():
    st.markdown("# <span class='glitch-icon'>🧩</span> Sliding Tile Puzzle", unsafe_allow_html=True)
    st.markdown("Arrange tiles to match the goal state.")

    GOAL_STATE = ((1,2,3),(4,5,6),(7,8,0))
    MOVES = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}

    # Utils
    def find_zero(state):
        for i in range(3):
            for j in range(3):
                if state[i][j] == 0: return i, j
    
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

    def astar_solver(start):
        pq = [(heuristic(start), 0, start, [])]
        visited = set()
        while pq:
            _, g, state, path = heapq.heappop(pq)
            if state == GOAL_STATE: return path + [state]
            if state in visited: continue
            visited.add(state)
            for n in get_neighbors(state):
                heapq.heappush(pq, (g + 1 + heuristic(n), g + 1, n, path + [state]))

    def shuffle_board(difficulty="Medium"):
        state = GOAL_STATE
        steps = {"Easy": 10, "Medium": 30, "Hard": 60}.get(difficulty, 30)
        prev = None
        for _ in range(steps):
             neighbors = get_neighbors(state)
             if prev in neighbors and len(neighbors) > 1: neighbors.remove(prev)
             prev = state
             state = random.choice(neighbors)
        return state

    # State
    if "p8_board" not in st.session_state:
        st.session_state.p8_board = shuffle_board("Medium")
        st.session_state.p8_moves = 0
        st.session_state.p8_solving = False
        st.session_state.p8_solution_path = []

    # Auto-Play Logic
    if st.session_state.p8_solving and st.session_state.p8_solution_path:
        # Progress one step
        next_step = st.session_state.p8_solution_path.pop(0)
        st.session_state.p8_board = next_step
        time.sleep(0.3) # Animation delay
        st.rerun()
    elif st.session_state.p8_solving and not st.session_state.p8_solution_path:
        st.session_state.p8_solving = False
        st.success("Solved!")

    # Controls
    with st.sidebar:
        st.markdown("### Puzzle Controls")
        diff = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)
        if st.button("🔄 Shuffle", type="primary"):
            st.session_state.p8_board = shuffle_board(diff)
            st.session_state.p8_moves = 0
            st.session_state.p8_solving = False
            st.rerun()
            
        if st.button("🪄 Auto-Solve", type="primary"):
            path = astar_solver(st.session_state.p8_board)
            if path:
                st.session_state.p8_solution_path = path[1:] # Skip current
                st.session_state.p8_solving = True
                st.rerun()

    # Grid Renderer
    board = st.session_state.p8_board
    
    st.markdown("""
    <style>
        .tile {
            width: 80px; height: 80px;
            background: rgba(30, 41, 59, 0.6);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(56, 189, 248, 0.4);
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 36px; 
            font-weight: 800;
            color: #38bdf8; /* Bright Cyan text */
            text-shadow: 0 0 10px rgba(56, 189, 248, 0.6);
            box-shadow: 0 4px 6px rgba(0,0,0,0.2);
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .tile:hover { 
            transform: scale(1.05);
            border-color: #67e8f9;
            box-shadow: 0 0 15px rgba(56, 189, 248, 0.4);
            color: white;
        }
        .empty { background: transparent; border: none; box-shadow: none; cursor: default; }
    </style>
    """, unsafe_allow_html=True)

    # We use columns for layout
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        for r in range(3):
            cols = st.columns(3)
            for c in range(3):
                val = board[r][c]
                if val == 0:
                    cols[c].markdown('<div class="tile empty"></div>', unsafe_allow_html=True)
                else:
                    # Interactive tiling via invisible button overlay impossible with just markdown
                    # We use native buttons but style them or just keep standard buttons for reliability?
                    # Let's use the standard button but with our classes? No, Streamlit buttons take full width.
                    # We stick to standard buttons for interactivity, but styled.
                    
                    if cols[c].button(str(val), key=f"p8_{val}", use_container_width=True):
                         # Logic
                         zr, zc = find_zero(board)
                         if abs(r-zr) + abs(c-zc) == 1:
                             st.session_state.p8_board = swap(board, r, c, zr, zc)
                             st.session_state.p8_moves += 1
                             st.rerun()

    if board == GOAL_STATE and not st.session_state.p8_solving:
        st.balloons()
        st.success(f"Solved in {st.session_state.p8_moves} moves!")

    st.markdown(f"<h3 style='text-align: center'>Moves: {st.session_state.p8_moves}</h3>", unsafe_allow_html=True)

# ==========================================
# SUDOKU
# ==========================================
def app_sudoku():
    st.markdown("# <span class='glitch-icon'>🔢</span> Sudoku Pro", unsafe_allow_html=True)
    st.markdown("Fill the grid. Use 'Note Mode' to pencil in candidates.")

    # --- Logic ---
    def is_valid(board, r, c, num):
        for i in range(9):
            if board[r][i] == num or board[i][c] == num: return False
        sr, sc = 3*(r//3), 3*(c//3)
        for i in range(3):
            for j in range(3):
                if board[sr+i][sc+j] == num: return False
        return True

    def solve_logic(board):
        for r in range(9):
            for c in range(9):
                if board[r][c] == 0:
                    for num in range(1, 10):
                        if is_valid(board, r, c, num):
                            board[r][c] = num
                            if solve_logic(board): return True
                            board[r][c] = 0
                    return False
        return True

    def generate_sudoku(difficulty="Medium"):
        # 1. Fill diagonal chunks (independent)
        base = [[0]*9 for _ in range(9)]
        for k in range(0, 9, 3):
            nums = list(range(1, 10))
            random.shuffle(nums)
            for i in range(3):
                for j in range(3):
                    base[k+i][k+j] = nums.pop()
        
        # 2. Solve to fill rest
        solve_logic(base)
        solution = copy.deepcopy(base)
        
        # 3. Remove cells
        removals = {"Easy": 30, "Medium": 45, "Hard": 55}.get(difficulty, 40)
        attempts = removals
        while attempts > 0:
            r, c = random.randint(0,8), random.randint(0,8)
            if base[r][c] != 0:
                base[r][c] = 0
                attempts -= 1
        
        return base, solution

    # --- State ---
    if "sudo_state" not in st.session_state:
        board, sol = generate_sudoku("Medium")
        st.session_state.sudo_board = board
        st.session_state.sudo_sol = sol
        st.session_state.sudo_notes = {} # Key: (r,c), Value: set of nums
        st.session_state.sudo_selected = None # (r, c)
        st.session_state.sudo_mode = "Input" # "Input" or "Note"
        st.session_state.sudo_state = "active"

    # --- Controls ---
    with st.sidebar:
        st.markdown("### Sudoku Controls")
        diff = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1, key="sudo_diff")
        if st.button("🔄 New Game", use_container_width=True, type="primary"):
            board, sol = generate_sudoku(diff)
            st.session_state.sudo_board = board
            st.session_state.sudo_sol = sol
            st.session_state.sudo_notes = {}
            st.session_state.sudo_selected = None
            st.session_state.sudo_state = "active"
            st.rerun()

        st.markdown("---")
        # Toggle Mode
        mode = st.radio("Mode", ["Input", "Note"], horizontal=True)
        st.session_state.sudo_mode = mode

        st.markdown("---")
        if st.button("🏳️ Give Up / Solve", type="primary"):
            st.session_state.sudo_board = copy.deepcopy(st.session_state.sudo_sol)
            st.session_state.sudo_state = "solved"
            st.rerun()

    # --- Grid UI ---
    # Custom CSS for the grid to look nice
    st.markdown("""
    <style>
        .sudoku-cell {
            width: 40px; height: 40px;
            display: flex; align-items: center; justify-content: center;
            border: 1px solid #334155;
            cursor: pointer;
            font-size: 18px; font-weight: bold;
            user-select: none;
            transition: all 0.1s;
        }
        .sudoku-cell:hover { background-color: #3b82f6 !important; }
        .selected { border: 2px solid #60a5fa !important; background-color: #1e293b !important; }
        .note-grid {
            display: grid; grid-template-columns: repeat(3, 1fr);
            font-size: 8px; line-height: 8px; color: #94a3b8;
            width: 100%; height: 100%;
        }
    </style>
    """, unsafe_allow_html=True)

    # We use a trick: Streamlit buttons are hard to style tightly. 
    # Instead, we'll maintain state and render a grid of buttons, but that's slow.
    # Let's use the columns approach but cleaner.
    
    # Selection Handler
    def cell_click(r, c):
        st.session_state.sudo_selected = (r, c)

    # Numpad Handler
    def num_input(n):
        sel = st.session_state.sudo_selected
        if not sel: return
        r, c = sel
        
        # Don't edit initial filled cells (we need to track initial board... 
        # actually for simplicity, if it matches solution, we might lock it, 
        # but let's just valid if it's 0 currently or we need to track 'fixed')
        # For now, simplistic: if it was generated non-zero, it's fixed? 
        # We need to track 'original' indices.
        # Let's add 'fixed' set to state if not present
        if "sudo_fixed" not in st.session_state:
             # simple heuristic: if we just started, non-zeros are fixed.
             # This is a weak point in restart. Handled in generate.
             pass 

        if st.session_state.sudo_mode == "Input":
            st.session_state.sudo_board[r][c] = n
            # Clear notes for this cell
            if (r,c) in st.session_state.sudo_notes:
                del st.session_state.sudo_notes[(r,c)]
        else: # Note mode
            if st.session_state.sudo_board[r][c] == 0:
                notes = st.session_state.sudo_notes.get((r,c), set())
                if n in notes: notes.remove(n)
                else: notes.add(n)
                st.session_state.sudo_notes[(r,c)] = notes

    # Fix for 'fixed' cells: we need to know which are fixed.
    if "sudo_fixed" not in st.session_state:
        st.session_state.sudo_fixed = set()
        for r in range(9):
            for c in range(9):
                if st.session_state.sudo_board[r][c] != 0:
                    st.session_state.sudo_fixed.add((r,c))

    # Grid Display
    # We will use 9 columns of container
    selected = st.session_state.sudo_selected
    
    # Main container
    with st.container():
        for r in range(9):
            cols = st.columns(9, gap="small")
            for c in range(9):
                is_fixed = (r,c) in st.session_state.sudo_fixed
                val = st.session_state.sudo_board[r][c]
                is_sel = (selected == (r,c))
                
                # Visuals
                lbl = ""
                if val != 0:
                    lbl = str(val)
                else:
                    # Show notes?
                    notes = st.session_state.sudo_notes.get((r,c), set())
                    if notes:
                        lbl = "".join(str(n) for n in sorted(notes)) # primitive note display

                # Color
                btn_type = "secondary"
                if is_fixed: btn_type = "primary" # Or different style if we could
                
                # We can't easily style individual buttons conditionally deep enough 
                # without custom components. We rely on the button label and state.
                
                # Unique key is crucial
                if cols[c].button(lbl if lbl else " ", key=f"c_{r}_{c}", help=f"Cell {r},{c}"):
                    if not is_fixed:
                        st.session_state.sudo_selected = (r, c)
                        st.rerun()
    
    # Numpad
    st.write("---")
    st.write(f"Selected: {selected if selected else 'None'} | Mode: **{st.session_state.sudo_mode}**")
    
    ncols = st.columns(10)
    for n in range(1, 10):
        if ncols[n-1].button(f"{n}", key=f"num_{n}"):
            num_input(n)
            st.rerun()
    if ncols[9].button("❌", key="clear"):
        num_input(0) # Clear
        st.rerun()

    # Check Win
    if st.session_state.sudo_board == st.session_state.sudo_sol:
         st.success("🎉 Solved Correctly!")
         st.balloons()


# ==========================================
# MAZE
# ==========================================
def app_maze():
    st.markdown("# <span class='glitch-icon'>🕸️</span> Infinite Maze", unsafe_allow_html=True)
    st.markdown("Navigate to the **Red Target**. 'Fog of War' hides the path!")

    ROWS, COLS = 15, 15

    # --- Generator (Recursive Backtracking) ---
    def generate_maze(rows, cols):
        maze = [['1' for _ in range(cols)] for _ in range(rows)]
        # Start at 1,1
        stack = [(1, 1)]
        maze[1][1] = '0'
        
        while stack:
            r, c = stack[-1]
            # Neighbors (jump 2 to leave walls)
            neighbors = []
            for dr, dc in [(-2,0), (2,0), (0,-2), (0,2)]:
                nr, nc = r+dr, c+dc
                if 1 <= nr < rows-1 and 1 <= nc < cols-1 and maze[nr][nc] == '1':
                    neighbors.append((dr, dc))
            
            if neighbors:
                dr, dc = random.choice(neighbors)
                # Break wall
                maze[r+dr//2][c+dc//2] = '0'
                maze[r+dr][c+dc] = '0'
                stack.append((r+dr, c+dc))
            else:
                stack.pop()
        
        # Set Start and Goal
        maze[1][1] = 'S'
        # Goal: randomly far away or bottom right (ensure it's 0)
        # Find a 0 near bottom right
        for r in range(rows-2, 0, -1):
            for c in range(cols-2, 0, -1):
                if maze[r][c] == '0':
                    maze[r][c] = 'G'
                    return maze
        return maze

    if "maze_layout" not in st.session_state:
        st.session_state.maze_layout = generate_maze(ROWS, COLS)
        st.session_state.maze_pos = (1, 1)
        st.session_state.maze_visited = set([(1, 1)]) # For Fog of War
        st.session_state.maze_started = time.time()

    # Controls
    with st.sidebar:
        st.markdown("### Maze Controls")
        if st.button("🔄 New Perma-Maze", type="primary"):
            st.session_state.maze_layout = generate_maze(ROWS, COLS)
            st.session_state.maze_pos = (1, 1)
            st.session_state.maze_visited = set([(1, 1)])
            st.session_state.maze_started = time.time()
            st.rerun()
        
        fog_mode = st.checkbox("🌫️ Fog of War", value=True)
        st.markdown("---")

    # Move Logic
    def move_player(dr, dc):
        cr, cc = st.session_state.maze_pos
        nr, nc = cr+dr, cc+dc
        layout = st.session_state.maze_layout
        if 0 <= nr < ROWS and 0 <= nc < COLS and layout[nr][nc] != '1':
            st.session_state.maze_pos = (nr, nc)
            st.session_state.maze_visited.add((nr, nc))
            
            # Check Win
            if layout[nr][nc] == 'G':
                st.balloons()
                st.success(f"🏆 Escaped in {time.time() - st.session_state.maze_started:.1f}s!")
            st.rerun()

    # Key Bindings (Invisible buttons? No, just the manual controls for now)
    # Better: Use on_click for direction buttons
    
    # Render
    layout = st.session_state.maze_layout
    pos = st.session_state.maze_pos
    visited = st.session_state.maze_visited
    
    # CSS Grid
    st.markdown(f"""
    <style>
        .maze-grid {{
            display: grid;
            grid-template-columns: repeat({COLS}, 1fr);
            gap: 2px;
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(4px);
            padding: 8px;
            border-radius: 12px;
            margin: auto;
            max-width: 500px;
            border: 1px solid rgba(56, 189, 248, 0.2);
            box-shadow: 0 0 20px rgba(0, 0, 0, 0.3);
        }}
        .maze-cell {{
            aspect-ratio: 1;
            border-radius: 4px;
            font-size: 1.2rem;
            transition: all 0.2s;
        }}
        /* Glowing emojis for game elements */
        .maze-entity {{
            filter: drop-shadow(0 0 5px rgba(255, 255, 255, 0.6));
            animation: bounce 1s infinite alternate;
        }}
        @keyframes bounce {{
             from {{ transform: translateY(0); }}
             to {{ transform: translateY(-2px); }}
        }}
    </style>
    """, unsafe_allow_html=True)
    
    cells_html = '<div class="maze-grid">'
    
    for r in range(ROWS):
        for c in range(COLS):
            val = layout[r][c]
            p = (r, c)
            
            # Visibility Logic
            is_visible = (not fog_mode) or (p in visited) or (abs(p[0]-pos[0]) + abs(p[1]-pos[1]) <= 1)
            
            # Default style (hidden/fog)
            bg_color = "#020617" 
            content = ""
            border = "none"
            extra_class = ""
            
            if is_visible:
                if val == '1': 
                    bg_color = "rgba(51, 65, 85, 0.5)" # Wall
                    border = "1px solid rgba(148, 163, 184, 0.2)"
                elif val == '0': 
                    bg_color = "rgba(15, 23, 42, 0.3)" # Path
                elif val == 'S': 
                    bg_color = "rgba(59, 130, 246, 0.2)"; 
                    content = "<span class='maze-entity'>🚩</span>"
                elif val == 'G': 
                    bg_color = "rgba(239, 68, 68, 0.2)"; 
                    content = "<span class='maze-entity'>🏆</span>"
                
                # Overlays
                if p == pos:
                    bg_color = "rgba(245, 158, 11, 0.2)"
                    content = "<span class='maze-entity' style='filter:drop-shadow(0 0 8px #f59e0b); font-size:1.4rem;'>🤖</span>"
                elif p in visited and val == '0':
                     # Breadcrumbs
                     content = "<span style='color:#38bdf8; opacity:0.5; font-size:0.6rem;'>●</span>"

            cells_html += f'<div class="maze-cell" style="background-color: {bg_color}; border: {border}; display:flex; align-items:center; justify-content:center;">{content}</div>'
    
    cells_html += '</div>'
    st.markdown(cells_html, unsafe_allow_html=True)

    # D-Pad
    st.write("")
    c1, c2, c3 = st.columns([1,1,1])
    with c2: st.button("⬆️", on_click=move_player, args=(-1, 0), key="m_u", use_container_width=True)
    
    c1, c2, c3 = st.columns([1,1,1])
    with c1: st.button("⬅️", on_click=move_player, args=(0, -1), key="m_l", use_container_width=True)
    with c2: st.button("⬇️", on_click=move_player, args=(1, 0), key="m_d", use_container_width=True)
    with c3: st.button("➡️", on_click=move_player, args=(0, 1), key="m_r", use_container_width=True)


# -----------------------------------------------------------------------------
# 0. COMPATIBILITY PATCH
# -----------------------------------------------------------------------------
if not hasattr(st, 'rerun'):
    if hasattr(st, 'experimental_rerun'):
        st.rerun = st.experimental_rerun
    else:
        def _rerun():
            st.warning("App requested a rerun, but your Streamlit version is too old. Please press 'R' to reload.")
        st.rerun = _rerun

# -----------------------------------------------------------------------------
# 4. ROUTER
# -----------------------------------------------------------------------------
try:
    if app_mode == "Home":
        app_home()
    elif app_mode == "8-Puzzle":
        app_8puzzle()
    elif app_mode == "Sudoku":
        app_sudoku()
    elif app_mode == "Maze Game":
        app_maze()
except Exception as e:
    st.error(f"An error occurred: {e}")
    st.code(str(e))
    # Optional: print traceback
    import traceback
    st.code(traceback.format_exc())
