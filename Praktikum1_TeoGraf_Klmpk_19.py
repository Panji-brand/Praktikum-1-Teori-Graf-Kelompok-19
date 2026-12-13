
import random

MAX_TREE = 16  # tree bisa sampai 2^n node, jadi dibatasi


# ---------- Tree ----------
class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = []


def build_tree(seq):
    root = Node()

    def grow(parent, start, last):
        for j in range(start, len(seq)):
            if last is None or seq[j] > last:
                child = Node(seq[j])
                parent.children.append(child)
                grow(child, j + 1, seq[j])

    grow(root, 0, None)
    return root


def count_nodes(node):
    return 1 + sum(count_nodes(c) for c in node.children)


def tree_height(node):
    return 0 if not node.children else 1 + max(tree_height(c) for c in node.children)


def longest_paths(node):
    """Semua path terpanjang dari node ke daun (tanpa nilai root)."""
    if not node.children:
        return [[] if node.value is None else [node.value]]
    best, result = -1, []
    for c in node.children:
        for p in longest_paths(c):
            if len(p) > best:
                best, result = len(p), [p]
            elif len(p) == best:
                result.append(p)
    prefix = [] if node.value is None else [node.value]
    return [prefix + p for p in result]


def print_tree(node, prefix="", is_last=True, is_root=True):
    if is_root:
        print("(root)")
    else:
        print(prefix + ("└── " if is_last else "├── ") + str(node.value))
        prefix += "    " if is_last else "│   "
    for i, c in enumerate(node.children):
        print_tree(c, prefix, i == len(node.children) - 1, False)


# verifikasi & deret panjang)
def lis_dp(seq):
    n = len(seq)
    if n == 0:
        return []
    dp, prev = [1] * n, [-1] * n
    for i in range(n):
        for j in range(i):
            if seq[j] < seq[i] and dp[j] + 1 > dp[i]:
                dp[i], prev[i] = dp[j] + 1, j
    k = max(range(n), key=lambda i: dp[i])
    out = []
    while k != -1:
        out.append(seq[k])
        k = prev[k]
    return out[::-1]


# solusi
def solve(seq):
    print(f"\nDeret input : {seq}  (n = {len(seq)})")
    if len(seq) > MAX_TREE:
        res = lis_dp(seq)
        print(f"[!] Lebih dari {MAX_TREE} elemen, tree tidak dibuat, pakai DP.")
        print(f"LIS (DP): {res}  (panjang {len(res)})")
        return

    root = build_tree(seq)
    paths = longest_paths(root)
    if input("Tampilkan gambar tree? (y/n): ").strip().lower() == "y":
        print()
        print_tree(root)

    v = count_nodes(root)
    print(f"\nVertex (v) = {v}, edge (e) = {v - 1}  -> e = v - 1 (Teorema 2-2)")
    print(f"Tinggi tree = {tree_height(root)}")
    print(f"Panjang LIS = {len(paths[0])}")
    print(f"Jumlah LIS  = {len(paths)}")
    for i, p in enumerate(paths, 1):
        print(f"  {i}. {p}")
    cocok = len(lis_dp(seq)) == len(paths[0])
    print(f"Verifikasi DP: {'cocok' if cocok else 'TIDAK cocok'}")


# menu
def main():
    while True:
        print("\n=== LIS dengan Tree ===")
        print("1. Input deret sendiri")
        print("2. Deret acak")
        print("3. Contoh slide (4,1,13,7,0,2,8,11,3)")
        print("0. Keluar")
        c = input("Pilih: ").strip()
        try:
            if c == "1":
                raw = input("Masukkan bilangan (pisah spasi/koma): ").replace(",", " ").split()
                solve([int(x) for x in raw])
            elif c == "2":
                n = int(input("Jumlah elemen: "))
                solve([random.randint(0, 20) for _ in range(max(n, 1))])
            elif c == "3":
                solve([4, 1, 13, 7, 0, 2, 8, 11, 3])
            elif c == "0":
                break
            else:
                print("Pilihan tidak valid, ketik 0-3.")
        except ValueError:
            print("Input tidak valid, harus bilangan bulat.")


if __name__ == "__main__":
    main()