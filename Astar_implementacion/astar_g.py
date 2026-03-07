import heapq
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple


@dataclass(order=True)
class PrioritizedNode:
    priority: float
    node: Any = field(compare=False)


@dataclass
class Node:
    state: Any
    parent: Optional["Node"] = None
    action: Optional[Any] = None
    g: float = 0.0   # costo acumulado
    h: float = 0.0   # heurística

    @property
    def f(self) -> float:
        return self.g + self.h

    def solution_path(self) -> List[Any]:
        path = []
        current = self
        while current is not None:
            path.append(current.state)
            current = current.parent
        return list(reversed(path))

    def solution_actions(self) -> List[Any]:
        actions = []
        current = self
        while current is not None and current.parent is not None:
            actions.append(current.action)
            current = current.parent
        return list(reversed(actions))


def astar_search(
    initial_state: Any,
    goal_test: Callable[[Any], bool],
    actions_fn: Callable[[Any], Iterable[Any]],
    result_fn: Callable[[Any, Any], Any],
    cost_fn: Callable[[Any, Any, Any], float],
    heuristic_fn: Callable[[Any], float],
    trace: bool = False
) -> Optional[Node]:
    """
    Implementación genérica de A*.

    Parámetros:
    - initial_state: estado inicial
    - goal_test(state): retorna True si state es meta
    - actions_fn(state): retorna acciones posibles
    - result_fn(state, action): retorna siguiente estado
    - cost_fn(state, action, next_state): costo del paso
    - heuristic_fn(state): h(n)
    - trace: imprime pasos de ejecución

    Retorna:
    - Node solución, o None si no hay solución
    """

    open_heap: List[PrioritizedNode] = []
    closed = set()

    start = Node(
        state=initial_state,
        parent=None,
        action=None,
        g=0.0,
        h=heuristic_fn(initial_state)
    )

    heapq.heappush(open_heap, PrioritizedNode(start.f, start))

    # mejor costo g conocido por estado
    best_g: Dict[Any, float] = {initial_state: 0.0}

    step = 0

    while open_heap:
        current = heapq.heappop(open_heap).node
        step += 1

        if trace:
            print(f"\nPaso {step}")
            print(f"Expandiendo: {current.state}")
            print(f"g={current.g}, h={current.h}, f={current.f}")

        if goal_test(current.state):
            if trace:
                print("Meta encontrada.")
            return current

        if current.state in closed:
            continue

        closed.add(current.state)

        for action in actions_fn(current.state):
            next_state = result_fn(current.state, action)
            step_cost = cost_fn(current.state, action, next_state)
            tentative_g = current.g + step_cost

            if next_state in closed and tentative_g >= best_g.get(next_state, float("inf")):
                continue

            if tentative_g < best_g.get(next_state, float("inf")):
                best_g[next_state] = tentative_g

                child = Node(
                    state=next_state,
                    parent=current,
                    action=action,
                    g=tentative_g,
                    h=heuristic_fn(next_state)
                )

                heapq.heappush(open_heap, PrioritizedNode(child.f, child))

                if trace:
                    print(f"  -> vecino: {next_state}")
                    print(f"     acción: {action}")
                    print(f"     g={child.g}, h={child.h}, f={child.f}")

    if trace:
        print("No existe camino a la meta.")

    return None