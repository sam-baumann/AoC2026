from collections.abc import Callable
from traceback import print_exc

class AoCProblem:
    def __init__(self, problem_no) -> None:
        test_input_name = f'inputs/{problem_no:02d}_test.txt' 
        input_name = f'inputs/{problem_no:02d}.txt'
        self.solution_p1: None | Callable = None
        self.solution_p2: None | Callable = None

        try:
            with open(test_input_name, 'r') as f:
                self.test_input = [x.strip() for x in f.readlines()]
        except OSError:
            self.test_input = None

        try:
            with open(input_name, 'r') as f:
                self.input = [x.strip() for x in f.readlines()]
        except OSError:
            self.input = None

    def define_solution(self, solution, part):
        if part == 1:
            self.solution_p1 = solution
        elif part == 2:
            self.solution_p2 = solution

    def test_solution_part(self, part):
        solution = self.solution_p1 if part == 1 else self.solution_p2
        if solution is not None:
            if self.test_input is not None:
                print(f"Test input part {part}:")
                try:
                    res = solution(self.test_input)
                    print(f'\tSolution: {res}')
                except Exception as e:
                    print(f'Ran into error')
                    print_exc()
            else:
                print("Test input not present, moving on \n")

            if self.input is not None:
                print(f"Input part {part}:")
                try:
                    res = solution(self.input)
                    print(f'\tSolution: {res}')
                except Exception as e:
                    print(f'Ran into error')
                    print_exc()
            else:
                print("Input not present, moving on \n")

        else:
            print(f'Solution for part {part} not present')

    def test_all(self):
        for i in range(1, 3):
            self.test_solution_part(i)