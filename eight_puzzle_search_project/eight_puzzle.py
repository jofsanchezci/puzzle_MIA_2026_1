
from typing import Tuple, Callable

State=Tuple[int,...]

GOAL=(1,2,3,4,5,6,7,8,0)

MOVES={"U":(-1,0),"D":(1,0),"L":(0,-1),"R":(0,1)}

def index_to_rc(i):
    return i//3,i%3

def rc_to_index(r,c):
    return r*3+c

def pretty(state):
    def cell(x): return "_" if x==0 else str(x)
    rows=[
        " ".join(cell(state[i]) for i in range(0,3)),
        " ".join(cell(state[i]) for i in range(3,6)),
        " ".join(cell(state[i]) for i in range(6,9)),
    ]
    return "\n".join(rows)

def inversions(state):
    arr=[x for x in state if x!=0]
    inv=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                inv+=1
    return inv

def is_solvable(state):
    return inversions(state)%2==0

class EightPuzzleProblem:
    def __init__(self,start,goal=GOAL):
        self.start=start
        self.goal=goal

    def initial_state(self):
        return self.start

    def goal_test(self,state):
        return state==self.goal

    def actions(self,state):
        z=state.index(0)
        r,c=index_to_rc(z)
        for a in ["U","D","L","R"]:
            dr,dc=MOVES[a]
            nr=r+dr
            nc=c+dc
            if 0<=nr<3 and 0<=nc<3:
                yield a

    def result(self,state,action):
        z=state.index(0)
        r,c=index_to_rc(z)
        dr,dc=MOVES[action]
        nr=r+dr
        nc=c+dc
        nz=rc_to_index(nr,nc)
        s=list(state)
        s[z],s[nz]=s[nz],s[z]
        return tuple(s)

    def step_cost(self,state,action,next_state):
        return 1

def h_manhattan(goal=GOAL):
    goal_pos={v:index_to_rc(i) for i,v in enumerate(goal) if v!=0}
    def h(state):
        total=0
        for i,v in enumerate(state):
            if v==0: continue
            r,c=index_to_rc(i)
            gr,gc=goal_pos[v]
            total+=abs(r-gr)+abs(c-gc)
        return total
    return h
