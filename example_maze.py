
from graph_search import bfs, astar

class GridMazeProblem:

    def __init__(self, grid, start, goal):
        self.grid = grid
        self.R = len(grid)
        self.C = len(grid[0])
        self.start = start
        self.goal = goal

    def initial_state(self):
        return self.start

    def goal_test(self, state):
        return state == self.goal

    def actions(self, state):
        r, c = state

        moves = [
            ("U",-1,0),
            ("D",1,0),
            ("L",0,-1),
            ("R",0,1)
        ]

        for a,dr,dc in moves:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < self.R and 0 <= nc < self.C:
                if self.grid[nr][nc] != "#":
                    yield a

    def result(self, state, action):
        r,c = state

        if action=="U": return (r-1,c)
        if action=="D": return (r+1,c)
        if action=="L": return (r,c-1)
        if action=="R": return (r,c+1)

    def step_cost(self, state, action, next_state):
        return 1


def manhattan(goal):
    return lambda s: abs(s[0]-goal[0]) + abs(s[1]-goal[1])


maze = [
"....#..",
".##.#..",
"....#..",
"..###..",
"......."
]

start = (0,0)
goal = (4,6)

problem = GridMazeProblem(maze,start,goal)

print("BFS SOLUTION")
sol = bfs(problem, trace=True)
print("Steps:", sol.path_cost)
print("Path:", sol.solution_path())

print("\nA* SOLUTION")
sol = astar(problem, manhattan(goal), trace=True)
print("Steps:", sol.path_cost)
print("Path:", sol.solution_path())
