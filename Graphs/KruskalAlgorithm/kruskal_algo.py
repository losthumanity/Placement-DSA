#User function Template for python3
from typing import List

class DisjointSetUnion:
    def __init__(self, n):
        self.parent = list(range(n+1))
        self.size = [1] * (n+1)

    def find_u_parent(self, u):
        if u != self.parent[u]:
            self.parent[u] = self.find_u_parent(self.parent[u])
        return self.parent[u]

    def union_by_size(self, u, v):
        pu = self.find_u_parent(u)
        pv = self.find_u_parent(v)
        if pu==pv:
            return
        if self.size[pu] < self.size[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]
        else:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]


class Solution:
    def kruskalsMST(self, V: int, edges: List[List[int]]) -> int:
        mstWt = 0
        ds = DisjointSetUnion(V)
        edges.sort(key=lambda x: x[2])
        for u, v, wt in edges:
            if ds.find_u_parent(u) != ds.find_u_parent(v):
                mstWt += wt
                ds.union_by_size(u, v)
        return mstWt

if __name__ == '__main__':
    # Test case 1: Simple graph
    solution = Solution()

    # Graph with 4 vertices (0, 1, 2, 3)
    # Edges: [u, v, weight]
    edges1 = [
        [0, 1, 10],
        [0, 2, 6],
        [0, 3, 5],
        [1, 3, 15],
        [2, 3, 4]
    ]
    V1 = 4
    mst_weight1 = solution.kruskalsMST(V1, edges1)
    print(f"Test Case 1:")
    print(f"Graph with {V1} vertices")
    print(f"Edges: {edges1}")
    print(f"Minimum Spanning Tree Weight: {mst_weight1}")
    print()

    # Test case 2: Another graph
    edges2 = [
        [0, 1, 2],
        [0, 3, 6],
        [1, 2, 3],
        [1, 3, 8],
        [1, 4, 5],
        [2, 4, 7],
        [3, 4, 9]
    ]
    V2 = 5
    mst_weight2 = solution.kruskalsMST(V2, edges2)
    print(f"Test Case 2:")
    print(f"Graph with {V2} vertices")
    print(f"Edges: {edges2}")
    print(f"Minimum Spanning Tree Weight: {mst_weight2}")
    print()

    # Test case 3: Linear graph
    edges3 = [
        [0, 1, 1],
        [1, 2, 2],
        [2, 3, 3]
    ]
    V3 = 4
    mst_weight3 = solution.kruskalsMST(V3, edges3)
    print(f"Test Case 3:")
    print(f"Linear graph with {V3} vertices")
    print(f"Edges: {edges3}")
    print(f"Minimum Spanning Tree Weight: {mst_weight3}")
