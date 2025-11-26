from collections import defaultdict, deque

def ac3(domains, neighbors):
    queue = deque([(xi, xj) for xi in domains for xj in neighbors[xi]])
    pruned = []
    while queue:
        xi, xj = queue.popleft()
        revised = False
        for x in domains[xi][:]:
            if not any(x != y for y in domains[xj]):
                domains[xi].remove(x)
                pruned.append((xi,x))
                revised = True
        if revised:
            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    return pruned

def solve_csp(k, edges):
    variables = set()
    for u,v in edges:
        if u==v: return "failure"
        variables.update([u,v])
    domains = {v:list(range(1,k+1)) for v in variables}
    neighbors = defaultdict(list)
    for u,v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    def backtrack(assignment):
        if len(assignment)==len(variables):
            return assignment
        unassigned = [v for v in variables if v not in assignment]
        unassigned.sort(key=lambda var: len(domains[var]))
        var = unassigned[0]
        values = sorted(domains[var], key=lambda val: sum(val==assignment.get(n,None) for n in neighbors[var]))
        for val in values:
            assignment[var]=val
            snapshot = {v:list(domains[v]) for v in variables}
            domains[var] = [val]
            ac3(domains, neighbors)
            if all(domains[v] for v in variables):
                result = backtrack(assignment)
                if result: return result
            assignment.pop(var)
            for v in variables:
                domains[v]=snapshot[v]
        return None
    result = backtrack({})
    return f"SOLUTION: {result}" if result else "failure"
