"""Problem 3: Huffman coding (priority queue / min-heap implementation)."""
import heapq
import itertools


class HNode:
    def __init__(self, freq, symbol=None, left=None, right=None):
        self.freq, self.symbol, self.left, self.right = freq, symbol, left, right


def build_huffman(freqs, verbose=True):
    counter = itertools.count()      # tie-breaker keeps heap ordering deterministic
    heap = [(f, next(counter), HNode(f, s)) for s, f in freqs.items()]
    heapq.heapify(heap)
    step = 1
    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)
        f2, _, b = heapq.heappop(heap)
        parent = HNode(f1 + f2, None, a, b)
        if verbose:
            la = a.symbol or f"({a.freq})"
            lb = b.symbol or f"({b.freq})"
            print(f"Step {step}: merge {la}:{f1} + {lb}:{f2} -> node of weight {f1 + f2}")
        heapq.heappush(heap, (parent.freq, next(counter), parent))
        step += 1
    return heap[0][2]


def assign_codes(node, prefix="", codes=None):
    codes = {} if codes is None else codes
    if node.symbol is not None:
        codes[node.symbol] = prefix or "0"
    else:
        assign_codes(node.left, prefix + "0", codes)
        assign_codes(node.right, prefix + "1", codes)
    return codes


if __name__ == "__main__":
    freqs = {"a": 2, "b": 4, "c": 8, "d": 16, "e": 16}
    root = build_huffman(freqs)
    codes = assign_codes(root)
    print("\nSymbol  Freq  Code   Bits used (freq x length)")
    total = 0
    for s in sorted(freqs):
        bits = freqs[s] * len(codes[s])
        total += bits
        print(f"  {s}      {freqs[s]:>2}   {codes[s]:<5}  {freqs[s]} x {len(codes[s])} = {bits}")
    n = sum(freqs.values())
    print(f"\nEncoded file length  : {total} bits")
    print(f"Fixed 3-bit encoding : {3 * n} bits")
    print(f"Saving               : {3 * n - total} bits ({(3 * n - total) / (3 * n):.1%})")
