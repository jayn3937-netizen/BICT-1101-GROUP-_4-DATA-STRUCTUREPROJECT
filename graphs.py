"""Problem 4: Dijkstra's (and Prim's) algorithm on Figure 1 and Figure 2."""
import heapq

INF = float("inf")

FIG1_VERTS = list("ABCDEFGHIJKL")
FIG1_EDGES = [("A", "D", 4), ("B", "D", 8), ("B", "C", 2), ("C", "E", 5), ("C", "J", 10),
              ("D", "F", 6), ("D", "G", 3), ("D", "K", 6), ("D", "H", 9), ("E", "H", 4),
              ("E", "I", 9), ("E", "J", 2), ("F", "G", 1), ("F", "K", 7), ("G", "K", 4),
              ("H", "K", 6), ("H", "I", 3), ("I", "J", 7), ("J", "L", 1)]

FIG2_VERTS = list("ABCDEFGHIJ")
FIG2_EDGES = [("A", "B", 2), ("B", "C", 3), ("A", "D", 15), ("B", "D", 5), ("B", "E", 17),
              ("C", "E", 12), ("C", "F", 18), ("D", "E", 4), ("E", "F", 13), ("A", "I", 9),
              ("D", "G", 6), ("E", "G", 11), ("E", "H", 7), ("G", "H", 19), ("F", "H", 14),
              ("G", "I", 8), ("G", "J", 1), ("H", "J", 16), ("I", "J", 1)]


def adjacency_matrix(verts, edges):
    idx = {v: i for i, v in enumerate(verts)}
    m = [[0] * len(verts) for _ in verts]
    for u, v, w in edges:
        m[idx[u]][idx[v]] = m[idx[v]][idx[u]] = w
    return m


def print_matrix(verts, m):
    print("    " + " ".join(f"{v:>3}" for v in verts))
    for v, row in zip(verts, m):
        print(f"{v:>3} " + " ".join(f"{x:>3}" for x in row))


def dijkstra(verts, m, source, verbose=True):
    n, idx = len(verts), {v: i for i, v in enumerate(verts)}
    dist, prev, done = [INF] * n, [None] * n, [False] * n
    dist[idx[source]] = 0
    heap = [(0, idx[source])]
    step = 1
    while heap:
        d, u = heapq.heappop(heap)
        if done[u]:
            continue
        done[u] = True
        changes = []
        for v in range(n):
            if m[u][v] and not done[v] and d + m[u][v] < dist[v]:
                dist[v], prev[v] = d + m[u][v], u
                heapq.heappush(heap, (dist[v], v))
                changes.append(f"{verts[v]}={dist[v]}")
        if verbose:
            print(f"Step {step:>2}: visit {verts[u]} (dist {d}); updates: {', '.join(changes) or 'none'}")
        step += 1
    return dist, prev


def path_to(verts, prev, target):
    idx, path, cur = {v: i for i, v in enumerate(verts)}, [], None
    cur = idx[target]
    while cur is not None:
        path.append(verts[cur])
        cur = prev[cur]
    return path[::-1]


def prim(verts, m, start, verbose=True):
    n, idx = len(verts), {v: i for i, v in enumerate(verts)}
    in_tree, mst, total = {idx[start]}, [], 0
    while len(in_tree) < n:
        w, u, v = min((m[u][v], u, v) for u in in_tree for v in range(n)
                      if m[u][v] and v not in in_tree)
        in_tree.add(v)
        mst.append((verts[u], verts[v], w))
        total += w
        if verbose:
            print(f"  add edge {verts[u]}-{verts[v]} (weight {w})")
    return mst, total


def report(name, verts, edges, target=None):
    print("=" * 60)
    print(name)
    print("=" * 60)
    m = adjacency_matrix(verts, edges)
    print("\nAdjacency matrix:")
    print_matrix(verts, m)
    print("\nDijkstra from A:")
    dist, prev = dijkstra(verts, m, "A")
    print("\nShortest distances / paths from A:")
    for v in verts:
        p = " -> ".join(path_to(verts, prev, v))
        print(f"  A to {v}: cost {dist[verts.index(v)]:>2}   path {p}")
    if target:
        print(f"\nLowest-cost path A to {target}: "
              f"{' -> '.join(path_to(verts, prev, target))}  |  total cost = {dist[verts.index(target)]}")
    print("\nPrim's minimum spanning tree from A:")
    mst, total = prim(verts, m, "A")
    print(f"  MST total weight = {total}\n")


if __name__ == "__main__":
    report("FIGURE 1", FIG1_VERTS, FIG1_EDGES, target="L")
    report("FIGURE 2", FIG2_VERTS, FIG2_EDGES)
