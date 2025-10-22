import sys
from utils import parse_csp
from csp import solve_csp

file_path = sys.argv[1]
colors, edges = parse_csp(file_path)
solution = solve_csp(colors, edges)
print(solution)
