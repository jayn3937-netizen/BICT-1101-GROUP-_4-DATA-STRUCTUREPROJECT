import subprocess, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from problem1_hanoi import solve_hanoi
from problem2_traversals import build_tree, preorder, inorder, postorder, level_order
from problem3_huffman import build_huffman, assign_codes
from problem4_graphs import *

# ---------- Hanoi n=3 state diagram ----------
def hanoi_fig(n=3):
    moves = solve_hanoi(n)
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    states = [("Start", {k: v[:] for k, v in pegs.items()})]
    for i, (d, s, t) in enumerate(moves, 1):
        pegs[s].pop(); pegs[t].append(d)
        states.append((f"Move {i}: disk {d} {s}\u2192{t}", {k: v[:] for k, v in pegs.items()}))
    cols = 3; rows = (len(states) + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(10, 2.6 * rows))
    colors = ["#e6194b", "#f58231", "#3cb44b", "#4363d8"]
    for ax, (title, st) in zip(axes.flat, states):
        ax.set_xlim(0, 9); ax.set_ylim(-0.3, n + 1.2); ax.axis("off")
        ax.set_title(title, fontsize=9)
        ax.add_patch(Rectangle((0, -0.25), 9, 0.2, color="#555"))
        for j, p in enumerate("ABC"):
            cx = 1.5 + 3 * j
            ax.plot([cx, cx], [0, n + 0.5], color="#555", lw=3)
            ax.text(cx, -0.28, p, ha="center", va="top", fontsize=9, weight="bold")
            for h, d in enumerate(st[p]):
                w = 0.5 + 0.35 * d
                ax.add_patch(Rectangle((cx - w, h), 2 * w, 0.85, color=colors[d - 1], ec="k"))
                ax.text(cx, h + 0.42, str(d), ha="center", va="center", color="w", fontsize=8, weight="bold")
    for ax in list(axes.flat)[len(states):]:
        ax.axis("off")
    fig.suptitle(f"Tower of Hanoi, n = {n} (all {len(moves)} moves)", fontsize=11)
    fig.tight_layout(); fig.savefig("figs/hanoi3.png", dpi=150); plt.close(fig)

def recursion_tree():
    fig, ax = plt.subplots(figsize=(7, 3.4)); ax.axis("off")
    nodes = {(0, 0): "H(3,A,C,B)", (1, -2): "H(2,A,B,C)", (1, 2): "H(2,B,C,A)",
             (2, -3): "H(1,A,C,B)", (2, -1): "H(1,C,B,A)", (2, 1): "H(1,B,A,C)", (2, 3): "H(1,A,C,B)"}
    edges = [((0, 0), (1, -2)), ((0, 0), (1, 2)), ((1, -2), (2, -3)), ((1, -2), (2, -1)),
             ((1, 2), (2, 1)), ((1, 2), (2, 3))]
    for a, b in edges:
        ax.plot([a[1], b[1]], [-a[0], -b[0]], color="gray", zorder=1)
    for (l, x), t in nodes.items():
        ax.text(x, -l, t, ha="center", va="center", fontsize=8, zorder=2,
                bbox=dict(boxstyle="round", fc="#dbe9ff", ec="#345"))
    ax.text(-2, -0.55, "move disk 3: A\u2192C", fontsize=8, color="crimson", ha="center")
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(-2.5, 0.4)
    ax.set_title("Recursive call tree for n = 3 (H = hanoi(n, source, target, spare))", fontsize=9)
    fig.tight_layout(); fig.savefig("figs/hanoi_calls.png", dpi=150); plt.close(fig)

# ---------- Binary tree ----------
def pos31():
    pos = {}
    for k in range(1, 32):
        lvl = k.bit_length() - 1
        idx = k - 2 ** lvl
        pos[k] = ((idx + 0.5) * 32 / 2 ** lvl, -lvl)
    return pos

def draw_tree(order=None, title="", fname="", path_arrows=True):
    pos = pos31()
    fig, ax = plt.subplots(figsize=(10, 4.2)); ax.axis("off")
    for k in range(2, 32):
        p = k // 2
        ax.plot([pos[p][0], pos[k][0]], [pos[p][1], pos[k][1]], color="#888", zorder=1)
    rank = {v: i + 1 for i, v in enumerate(order)} if order else {}
    cmap = plt.get_cmap("viridis")
    for k, (x, y) in pos.items():
        fc = cmap(rank[k] / 31 * 0.85) if order else "#dbe9ff"
        ax.scatter([x], [y], s=520, c=[fc], edgecolors="k", zorder=3)
        ax.text(x, y, str(k), ha="center", va="center", fontsize=8, zorder=4,
                color="w" if order and rank[k] / 31 < 0.5 else "k", weight="bold")
        if order:
            ax.text(x, y - 0.3, f"#{rank[k]}", ha="center", fontsize=6.5, color="crimson", zorder=4)
    if order and path_arrows:
        for a, b in zip(order, order[1:]):
            ax.annotate("", xy=pos[b], xytext=pos[a], zorder=2,
                        arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.5, alpha=0.45,
                                        connectionstyle="arc3,rad=0.15", shrinkA=8, shrinkB=8))
    ax.set_title(title, fontsize=10); ax.set_ylim(-4.6, 0.4)
    fig.tight_layout(); fig.savefig(f"figs/{fname}.png", dpi=150); plt.close(fig)

def huffman_fig():
    freqs = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}
    fig, ax = plt.subplots(figsize=(7, 4.2)); ax.axis("off")
    P = {"root": (3, 0), "e": (1, -1), "n30": (4, -1), "d": (3, -2), "n14": (5, -2),
         "c": (4, -3), "n6": (6, -3), "a": (5.3, -4), "b": (6.7, -4)}
    lab = {"root": "46", "e": "e:16", "n30": "30", "d": "d:16", "n14": "14", "c": "c:8", "n6": "6",
           "a": "a:2", "b": "b:4"}
    E = [("root", "e", "0"), ("root", "n30", "1"), ("n30", "d", "0"), ("n30", "n14", "1"),
         ("n14", "c", "0"), ("n14", "n6", "1"), ("n6", "a", "0"), ("n6", "b", "1")]
    for a, b, w in E:
        ax.plot([P[a][0], P[b][0]], [P[a][1], P[b][1]], color="#666", zorder=1)
        mx, my = (P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2
        ax.text(mx - 0.12, my + 0.08, w, color="crimson", fontsize=10, weight="bold")
    for k, (x, y) in P.items():
        leaf = k in freqs
        ax.text(x, y, lab[k], ha="center", va="center", fontsize=9, zorder=3,
                bbox=dict(boxstyle="circle" if not leaf else "round", fc="#c8f2c8" if leaf else "#dbe9ff", ec="k"))
    ax.set_xlim(0, 8); ax.set_ylim(-4.6, 0.5)
    ax.set_title("Final Huffman tree (left edge = 0, right edge = 1)", fontsize=10)
    fig.tight_layout(); fig.savefig("figs/huffman_tree.png", dpi=150); plt.close(fig)

def draw_graph(verts, edges, pos, fname, title, path=None, mst=None, size=(9, 5.4)):
    fig, ax = plt.subplots(figsize=size); ax.axis("off")
    pe = {frozenset(e) for e in zip(path, path[1:])} if path else set()
    me = {frozenset((u, v)) for u, v, _ in mst} if mst else set()
    for u, v, w in edges:
        k = frozenset((u, v))
        col, lw = ("#c0392b", 3.5) if k in pe else (("#1e8449", 3) if k in me else ("#999", 1.5))
        ax.plot([pos[u][0], pos[v][0]], [pos[u][1], pos[v][1]], color=col, lw=lw, zorder=1)
        mx, my = (pos[u][0] + pos[v][0]) / 2, (pos[u][1] + pos[v][1]) / 2
        ax.text(mx, my, str(w), fontsize=10, ha="center", va="center", zorder=2, weight="bold",
                bbox=dict(boxstyle="round,pad=0.15", fc="w", ec="none"))
    for v in verts:
        ax.scatter(*pos[v], s=900, c="#cfd8dc", edgecolors="k", zorder=3)
        ax.text(*pos[v], v, ha="center", va="center", fontsize=11, weight="bold", zorder=4)
    ax.set_title(title, fontsize=11); ax.set_aspect("equal")
    fig.tight_layout(); fig.savefig(f"figs/{fname}.png", dpi=150); plt.close(fig)

POS1 = {"A": (0, 5), "B": (4, 5.2), "C": (7, 5.2), "D": (3, 3.6), "E": (6, 3), "F": (0.7, 1.9),
        "G": (2.3, 1.9), "H": (4.3, 1.9), "I": (6, 1.9), "J": (7.8, 1.9), "K": (2.7, 0.2), "L": (7.8, 0.2)}
POS2 = {"A": (0, 4), "B": (3, 4), "C": (6, 4), "D": (2, 2.8), "E": (3.6, 2.6), "F": (7, 2.6),
        "G": (3.2, 1.2), "H": (5.2, 1.2), "I": (1.2, -0.6), "J": (4.2, -0.6)}

def terminal(cmd, fname, stdin=None, maxlines=60):
    out = subprocess.run(cmd, input=stdin, capture_output=True, text=True).stdout.rstrip().split("\n")
    out = out[:maxlines]
    h = 0.19 * len(out) + 0.6
    fig = plt.figure(figsize=(9, h)); fig.patch.set_facecolor("#1e1e1e")
    fig.text(0.02, 1 - 0.3 / h, "$ " + " ".join(cmd[:2]), color="#7CFC00", family="monospace", fontsize=8, va="top")
    fig.text(0.02, 1 - 0.55 / h, "\n".join(out), color="#e0e0e0", family="monospace", fontsize=7.2, va="top", linespacing=1.25)
    fig.savefig(f"figs/{fname}.png", dpi=150, facecolor=fig.get_facecolor()); plt.close(fig)

if __name__ == "__main__":
    hanoi_fig(3); recursion_tree()
    r = build_tree()
    draw_tree(None, "Binary tree from the project image (31 nodes, 5 levels)", "tree_structure")
    for name, order, t in [("pre", preorder(r, []), "Pre-order (Root, Left, Right)"),
                           ("in", inorder(r, []), "In-order (Left, Root, Right)"),
                           ("post", postorder(r, []), "Post-order (Left, Right, Root)"),
                           ("level", level_order(r), "Level-order (breadth-first, level by level)")]:
        draw_tree(order, f"{t}: node colour/#label = visit order", f"trav_{name}")
    huffman_fig()
    m1 = adjacency_matrix(FIG1_VERTS, FIG1_EDGES)
    d1, p1 = dijkstra(FIG1_VERTS, m1, "A", False)
    draw_graph(FIG1_VERTS, FIG1_EDGES, POS1, "fig1_graph", "Figure 1 with the lowest-cost path A to L (red, cost 20)",
               path=path_to(FIG1_VERTS, p1, "L"))
    mst1, _ = prim(FIG1_VERTS, m1, "A", False)
    draw_graph(FIG1_VERTS, FIG1_EDGES, POS1, "fig1_mst", "Figure 1: Prim's minimum spanning tree (green, total 35)", mst=mst1)
    m2 = adjacency_matrix(FIG2_VERTS, FIG2_EDGES)
    d2, p2 = dijkstra(FIG2_VERTS, m2, "A", False)
    sp = [(path_to(FIG2_VERTS, p2, v)[-2], v, 0) for v in FIG2_VERTS if v != "A"]
    draw_graph(FIG2_VERTS, FIG2_EDGES, POS2, "fig2_graph", "Figure 2 with Dijkstra's shortest-path tree from A (green)", mst=sp)
    mst2, _ = prim(FIG2_VERTS, m2, "A", False)
    draw_graph(FIG2_VERTS, FIG2_EDGES, POS2, "fig2_mst", "Figure 2: Prim's minimum spanning tree (green, total 42)", mst=mst2)
    terminal(["python3", "problem1_hanoi.py"], "run_hanoi", stdin="3\n")
    terminal(["python3", "problem2_traversals.py"], "run_trees")
    terminal(["python3", "problem3_huffman.py"], "run_huffman")
    terminal(["python3", "problem4_graphs.py"], "run_graphs1", maxlines=58)
    print("done")
