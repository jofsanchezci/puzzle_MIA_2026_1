
from graph_search import bfs,ucs,astar
from eight_puzzle import EightPuzzleProblem,pretty,is_solvable,h_manhattan

start=(1,2,3,4,0,6,7,5,8)

print("Estado inicial:")
print(pretty(start))
print("Resoluble:",is_solvable(start))

problem=EightPuzzleProblem(start)

sol=bfs(problem)
print("\nBFS movimientos:",len(sol.solution_actions()))

sol=ucs(problem)
print("UCS movimientos:",len(sol.solution_actions()))

sol=astar(problem,h_manhattan())
print("A* movimientos:",len(sol.solution_actions()))
