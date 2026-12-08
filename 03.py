from aocproblem import AoCProblem
from GridTools import GridTools

problem = AoCProblem(3)

def pt1_solution(input):
    grid = GridTools(gridLines=input)

problem.define_solution(pt1_solution, 1)

problem.test_all()