def parse_csp(file_path):
    colors = 0
    edges = []
    with open(file_path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("colors="):
                colors = int(line.split("=")[1])
            else:
                u, v = map(int, line.split(","))
                edges.append((u,v))
    return colors, edges
