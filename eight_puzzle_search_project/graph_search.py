
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Protocol, Callable
from collections import deque
import heapq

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

class QueueFringe:
    def __init__(self):
        self.q = deque()
    def insert(self,node):
        self.q.append(node)
    def remove_front(self):
        return self.q.popleft()
    def empty(self):
        return not self.q

class StackFringe:
    def __init__(self):
        self.s=[]
    def insert(self,node):
        self.s.append(node)
    def remove_front(self):
        return self.s.pop()
    def empty(self):
        return not self.s

class PriorityFringe:
    def __init__(self,priority_fn:Callable[[Node],float]):
        self.heap=[]
        self.counter=0
        self.priority_fn=priority_fn
    def insert(self,node):
        p=self.priority_fn(node)
        self.counter+=1
        heapq.heappush(self.heap,(p,self.counter,node))
    def remove_front(self):
        return heapq.heappop(self.heap)[2]
    def empty(self):
        return not self.heap

def graph_search(problem:Problem,fringe,trace=False):
    closed=set()
    best_g={}
    start=Node(problem.initial_state())
    fringe.insert(start)
    best_g[start.state]=0
    step=0

    while True:
        if fringe.empty():
            return None

        node=fringe.remove_front()
        step+=1

        if node.path_cost > best_g.get(node.state,float("inf")):
            continue

        if trace:
            print("Expand:",node.state)

        if problem.goal_test(node.state):
            return node

        if node.state in closed:
            continue

        closed.add(node.state)

        for action in problem.actions(node.state):
            child_state=problem.result(node.state,action)
            cost=node.path_cost + problem.step_cost(node.state,action,child_state)

            if cost < best_g.get(child_state,float("inf")):
                best_g[child_state]=cost
                child=Node(child_state,node,action,cost)
                fringe.insert(child)

def bfs(problem,trace=False):
    return graph_search(problem,QueueFringe(),trace)

def ucs(problem,trace=False):
    return graph_search(problem,PriorityFringe(lambda n:n.path_cost),trace)

def astar(problem,h,trace=False):
    return graph_search(problem,PriorityFringe(lambda n:n.path_cost+h(n.state)),trace)
