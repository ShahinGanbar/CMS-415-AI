import time
import heapq

def astar(graph, start, goal, heuristic, coords):
    g_cost = {v: float("inf") for v in graph}
    parent = {v: None for v in graph}
    g_cost[start] = 0
    heap = [(heuristic(start, 0, coords, goal), start)]
    expanded = pushes = max_frontier = 0
    t0 = time.perf_counter()
    while heap:
        f, node = heapq.heappop(heap)
        if g_cost[node] < f - heuristic(node, g_cost[node], coords, goal):
            continue
        expanded += 1
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            t1 = time.perf_counter()
            return {"Optimal cost": g_cost[goal], "Path": path[::-1], "Expanded": expanded, "Pushes": pushes, "Max frontier": max_frontier, "Runtime (s)": t1-t0}
        for neighbor, w in graph[node]:
            tentative_g = g_cost[node] + w
            if tentative_g < g_cost[neighbor]:
                g_cost[neighbor] = tentative_g
                parent[neighbor] = node
                f_score = tentative_g + heuristic(neighbor, tentative_g, coords, goal)
                heapq.heappush(heap, (f_score, neighbor))
                pushes += 1
        max_frontier = max(max_frontier, len(heap))
    t1 = time.perf_counter()
    return {"Optimal cost": "NO PATH", "Expanded": expanded, "Pushes": pushes, "Max frontier": max_frontier, "Runtime (s)": t1-t0}
