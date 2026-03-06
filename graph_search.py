
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Protocol, Tuple, Callable
from collections import deque
import heapq

# -------------------------
# Node definition
# -------------------------

@dataclass
class Node:
    state: Any
    parent: Optional["Node"] = None
    action: Optional[Any] = None
    path_cost: float = 0.0

    def solution_path(self) -> List[Any]:
        path = []
        n = self
        while n is not None:
            path.append(n.state)
            n = n.parent
        return list(reversed(path))

    def solution_actions(self) -> List[Any]:
        actions = []
        n = self
        while n is not None and n.parent is not None:
            actions.append(n.action)
            n = n.parent
        return list(reversed(actions))


class Problem(Protocol):
    def initial_state(self) -> Any: ...
    def goal_test(self, state: Any) -> bool: ...
    def actions(self, state: Any) -> Iterable[Any]: ...
    def result(self, state: Any, action: Any) -> Any: ...
    def step_cost(self, state: Any, action: Any, next_state: Any) -> float: ...


# -------------------------
# Fringe structures
# -------------------------

class QueueFringe:
    # FIFO for BFS
    def __init__(self):
        self.q = deque()

    def insert(self, node: Node):
        self.q.append(node)

    def remove_front(self):
        return self.q.popleft()

    def empty(self):
        return not self.q


class StackFringe:
    # LIFO for DFS
    def __init__(self):
        self.s = []

    def insert(self, node: Node):
        self.s.append(node)

    def remove_front(self):
        return self.s.pop()

    def empty(self):
        return not self.s


class PriorityFringe:
    # Used for UCS and A*
    def __init__(self, priority_fn: Callable[[Node], float]):
        self.heap = []
        self.counter = 0
        self.priority_fn = priority_fn

    def insert(self, node: Node):
        priority = self.priority_fn(node)
        self.counter += 1
        heapq.heappush(self.heap, (priority, self.counter, node))

    def remove_front(self):
        return heapq.heappop(self.heap)[2]

    def empty(self):
        return not self.heap


# -------------------------
# Graph search algorithm
# -------------------------

def graph_search(problem: Problem, fringe, trace=False):

    closed = set()
    best_g: Dict[Any, float] = {}

    start = Node(problem.initial_state())
    fringe.insert(start)
    best_g[start.state] = 0

    step = 0

    while True:

        if fringe.empty():
            if trace:
                print("FAILURE")
            return None

        node = fringe.remove_front()
        step += 1

        if node.path_cost > best_g.get(node.state, float("inf")):
            continue

        if trace:
            print(f"Step {step} | Expand: {node.state} | Cost: {node.path_cost}")

        if problem.goal_test(node.state):
            if trace:
                print("GOAL FOUND")
            return node

        if node.state in closed:
            continue

        closed.add(node.state)

        for action in problem.actions(node.state):

            child_state = problem.result(node.state, action)
            cost = node.path_cost + problem.step_cost(node.state, action, child_state)

            if cost < best_g.get(child_state, float("inf")):

                best_g[child_state] = cost
                child = Node(child_state, node, action, cost)
                fringe.insert(child)

                if trace:
                    print("  -> push:", child_state)


# -------------------------
# Helper wrappers
# -------------------------

def bfs(problem, trace=False):
    return graph_search(problem, QueueFringe(), trace)

def dfs(problem, trace=False):
    return graph_search(problem, StackFringe(), trace)

def ucs(problem, trace=False):
    return graph_search(problem, PriorityFringe(lambda n: n.path_cost), trace)

def astar(problem, h, trace=False):
    return graph_search(problem, PriorityFringe(lambda n: n.path_cost + h(n.state)), trace)
