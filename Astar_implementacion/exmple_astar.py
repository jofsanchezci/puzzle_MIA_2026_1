from astar_g import astar_search
graph = {
    "A": {"B": 1, "C": 4},
    "B": {"D": 2, "E": 5},
    "C": {"E": 1},
    "D": {"F": 4},
    "E": {"F": 1},
    "F": {}
}

heuristic = {
    "A": 5,
    "B": 4,
    "C": 2,
    "D": 4,
    "E": 1,
    "F": 0
}


def goal_test(state):
    return state == "F"

def actions_fn(state):
    return graph[state].keys()

def result_fn(state, action):
    return action

def cost_fn(state, action, next_state):
    return graph[state][next_state]

def heuristic_fn(state):
    return heuristic[state]


solution = astar_search(
    initial_state="A",
    goal_test=goal_test,
    actions_fn=actions_fn,
    result_fn=result_fn,
    cost_fn=cost_fn,
    heuristic_fn=heuristic_fn,
    trace=True
)

if solution:
    print("\nCamino solución:", solution.solution_path())
    print("Acciones:", solution.solution_actions())
    print("Costo total:", solution.g)
else:
    print("No se encontró solución.")