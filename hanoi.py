"""Problem 1: Tower of Hanoi using recursion."""


def hanoi(n, source, target, auxiliary, moves):
    """Move n disks from source to target using auxiliary as the spare peg."""
    if n == 0:                       # base case: nothing to move
        return
    hanoi(n - 1, source, auxiliary, target, moves)   # 1) clear the top n-1 disks
    moves.append((n, source, target))                # 2) move the largest disk
    hanoi(n - 1, auxiliary, target, source, moves)   # 3) put the n-1 disks back on top


def solve_hanoi(n):
    moves = []
    hanoi(n, "A", "C", "B", moves)
    return moves


def show_state(n, moves):
    """Replay the moves and print the three pegs after every move."""
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    print(f"  Start        : A={pegs['A']}  B={pegs['B']}  C={pegs['C']}")
    for i, (disk, src, dst) in enumerate(moves, 1):
        pegs[src].pop()
        pegs[dst].append(disk)
        print(f"  After move {i:>2}: A={pegs['A']}  B={pegs['B']}  C={pegs['C']}")


if __name__ == "__main__":
    n = int(input("Enter the number of disks (n): "))
    moves = solve_hanoi(n)
    print(f"\nSolving Tower of Hanoi for n = {n} disks (A -> C, using B)\n")
    for i, (disk, src, dst) in enumerate(moves, 1):
        print(f"Move {i:>2}: Move disk {disk} from {src} to {dst}")
    print(f"\nTotal moves = {len(moves)}  (2^{n} - 1 = {2**n - 1})\n")
    if n <= 4:
        show_state(n, moves)
