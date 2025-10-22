import math
import heapq

def parse_graph(file_path):
    graph = {}
    coords = {}
    source = destination = None
    with open(file_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("S,"):
                source = int(line.split(",")[1])
            elif line.startswith("D,"):
                destination = int(line.split(",")[1])
            elif len(line.split(",")) == 2:
                v, cell_id = map(int, line.split(","))
                graph[v] = []
                coords[v] = (cell_id // 10, cell_id % 10)
            elif len(line.split(",")) == 3:
                u, v, w = map(int, line.split(","))
                graph[u].append((v, w))
                graph[v].append((u, w))
    return graph, source, destination, coords

def h_zero(n, g, coords, goal):
    return 0

def h_euclidean(n, g, coords, goal):
    x1, y1 = coords[n]
    x2, y2 = coords[goal]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def h_manhattan(n, g, coords, goal):
    x1, y1 = coords[n]
    x2, y2 = coords[goal]
    return abs(x1 - x2) + abs(y1 - y2)
