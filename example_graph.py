
from graph_search import bfs, dfs, ucs

class GraphProblem:

    def __init__(self, graph, start, goal):
        self.graph = graph
        self.start = start
        self.goal = goal

    def initial_state(self):
        return self.start

    def goal_test(self, state):
        return state == self.goal

    def actions(self, state):
        return self.graph.get(state, {}).keys()

    def result(self, state, action):
        return action

    def step_cost(self, state, action, next_state):
        return self.graph[state][next_state]


graph = {
    "A": {"B": 1, "C": 4},
    "B": {"D": 2, "E": 7},
    "C": {"D": 1},
    "D": {"E": 3},
    "E": {}
}

problem = GraphProblem(graph, "A", "E")

print("BFS")
sol = bfs(problem, trace=True)
print("Path:", sol.solution_path(), "Cost:", sol.path_cost)

print("\nDFS")
sol = dfs(problem, trace=True)
print("Path:", sol.solution_path(), "Cost:", sol.path_cost)

print("\nUCS")
sol = ucs(problem, trace=True)
print("Path:", sol.solution_path(), "Cost:", sol.path_cost)
