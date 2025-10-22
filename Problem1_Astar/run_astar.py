import sys
from astar import astar
from utils import parse_graph, h_zero, h_euclidean, h_manhattan

file_path = sys.argv[1]
graph, source, destination, coords = parse_graph(file_path)

for mode, heuristic in [("UCS", h_zero), ("A* Euclidean", h_euclidean), ("A* Manhattan", h_manhattan)]:
    result = astar(graph, source, destination, heuristic, coords)
    print(f"MODE: {mode}")
    for k, v in result.items():
        print(f"{k}: {v}")
