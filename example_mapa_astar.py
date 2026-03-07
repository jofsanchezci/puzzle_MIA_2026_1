from graph_search import astar

graph = {
    "Bogotá": {"Tunja": 140, "Villavicencio": 120, "Ibagué": 200, "Medellín": 415},
    "Medellín": {"Bogotá": 415, "Manizales": 190, "Montería": 380, "Quibdó": 240, "Pereira": 210},
    "Cali": {"Popayán": 135, "Buenaventura": 120, "Pereira": 210, "Ibagué": 240, "Neiva": 280},
    "Barranquilla": {"Cartagena": 120, "Santa Marta": 90, "Valledupar": 280, "Montería": 340},
    "Cartagena": {"Barranquilla": 120, "Montería": 280, "Sincelejo": 130},
    "Santa Marta": {"Barranquilla": 90, "Valledupar": 220, "Riohacha": 160},
    "Cúcuta": {"Bucaramanga": 195, "Pamplona": 70, "Ocaña": 120},
    "Bucaramanga": {"Cúcuta": 195, "Barrancabermeja": 120, "Tunja": 260, "Bogotá": 400},
    "Pereira": {"Medellín": 210, "Manizales": 55, "Armenia": 45, "Cali": 210},
    "Manizales": {"Medellín": 190, "Pereira": 55, "Ibagué": 110, "Bogotá": 290},
    "Ibagué": {"Bogotá": 200, "Cali": 240, "Manizales": 110, "Neiva": 210},
    "Villavicencio": {"Bogotá": 120, "Yopal": 230, "Granada": 90},
    "Pasto": {"Popayán": 280, "Ipiales": 80, "Tumaco": 290},
    "Popayán": {"Cali": 135, "Pasto": 280, "Neiva": 310},
    "Neiva": {"Ibagué": 210, "Popayán": 310, "Cali": 280, "Bogotá": 315},
    "Valledupar": {"Santa Marta": 220, "Barranquilla": 280, "Riohacha": 140, "Bucaramanga": 380},
    "Montería": {"Cartagena": 280, "Medellín": 380, "Sincelejo": 110, "Barranquilla": 340},
    "Armenia": {"Pereira": 45, "Cali": 180, "Ibagué": 120},
    "Tunja": {"Bogotá": 140, "Bucaramanga": 260, "Duitama": 45},
    "Quibdó": {"Medellín": 240, "Pereira": 180},
    "Sincelejo": {"Cartagena": 130, "Montería": 110},
    "Riohacha": {"Santa Marta": 160, "Valledupar": 140, "Maicao": 80},
    "Ipiales": {"Pasto": 80},
    "Buenaventura": {"Cali": 120},
    "Tumaco": {"Pasto": 290},
    "Barrancabermeja": {"Bucaramanga": 120, "Medellín": 320},
    "Pamplona": {"Cúcuta": 70, "Bucaramanga": 130},
    "Ocaña": {"Cúcuta": 120},
    "Yopal": {"Villavicencio": 230, "Tunja": 210},
    "Granada": {"Villavicencio": 90},
    "Duitama": {"Tunja": 45},
    "Maicao": {"Riohacha": 80}
}

# Heurística estimada hacia Cali.
# Para una heurística estrictamente admisible, lo ideal es usar
# distancias geográficas en línea recta o h(n)=0.
heuristic_to_cali = {
    "Bogotá": 300,
    "Tunja": 380,
    "Villavicencio": 360,
    "Ibagué": 120,
    "Medellín": 260,
    "Manizales": 160,
    "Pereira": 170,
    "Cali": 0,
    "Barranquilla": 700,
    "Cartagena": 660,
    "Santa Marta": 760,
    "Cúcuta": 540,
    "Bucaramanga": 420,
    "Pasto": 250,
    "Popayán": 110,
    "Neiva": 240,
    "Valledupar": 650,
    "Montería": 520,
    "Armenia": 140,
    "Quibdó": 220,
    "Sincelejo": 610,
    "Riohacha": 830,
    "Ipiales": 320,
    "Buenaventura": 95,
    "Tumaco": 260,
    "Barrancabermeja": 390,
    "Pamplona": 500,
    "Ocaña": 470,
    "Yopal": 420,
    "Granada": 390,
    "Duitama": 360,
    "Maicao": 900
}


class ColombiaProblem:
    def __init__(self, start, goal):
        self.start = start
        self.goal = goal

    def initial_state(self):
        return self.start

    def goal_test(self, state):
        return state == self.goal

    def actions(self, state):
        return graph[state].keys()

    def result(self, state, action):
        return action

    def step_cost(self, state, action, next_state):
        return graph[state][next_state]


def heuristic_fn(state):
    return heuristic_to_cali.get(state, 0)


def main():
    start = "Barranquilla"
    goal = "Cali"

    problem = ColombiaProblem(start, goal)
    solution = astar(problem, heuristic_fn, trace=True)

    if solution:
        print("\n=== RESULTADO ===")
        print("Ruta encontrada:", " -> ".join(solution.solution_path()))
        print("Costo total:", solution.path_cost)
        print("Número de ciudades recorridas:", len(solution.solution_path()))
    else:
        print("No se encontró solución.")


if __name__ == "__main__":
    main()
