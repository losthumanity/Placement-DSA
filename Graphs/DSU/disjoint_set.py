class DisjointSet:
    def __init__(self, n):
        self.rank = [0] * (n+1)
        self.rank = [1] * (n+1)
        self.parent = list(range(n+1))

    # def find_parent(self, node):
    #     if node == self.parent[node]:
    #         return node
    #     self.parent[node] = self.find_parent(self.parent[node])
    #     return self.parent[node]

    def find_u_par(self, node):
        if node == self.parent[node]:
            return node
        ulp = self.find_u_par(self.parent[node])
        self.parent[node] = ulp
        return ulp

    def union_by_rank(self, u, v):
        pu = self.find_u_par(u)
        pv = self.find_u_par(v)

        if pu == pv:
            return
        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pu] > self.rank[pv]:
            self.parent[pv] = pu
        else:
            self.parent[pu] = pv
            self.rank[pv] += 1

    def union_by_size(self, u, v):
        pu = self.find_u_par(u)
        pv = self.find_u_par(v)

        if pu == pv:
            return
        elif self.size[pu] < self.size[pv]:
            self.parent[pu] = pv
            self.size[pv] += self.size[pu]
        else:
            self.parent[pv] = pu
            self.size[pu] += self.size[pv]

if __name__ == '__main__':
    ds = DisjointSet(7)
    # 1 2 3 4 5 6 7
    ds.union_by_rank(1, 2)
    # (1->2) 3 4 5 6 7
    ds.union_by_rank(2, 3)
    # (1 -> 2 <- 3) 4 5 6 7
    ds.union_by_rank(4, 5)
    # (1 -> 2 <- 3) (4 -> 5) 6 7
    ds.union_by_rank(6, 7)
    # (1 -> 2 <- 3) (4 -> 5) (6 -> 7)
    ds.union_by_rank(5, 6)
    # (1 -> 2 <- 3) (4 -> 5 -> 7 <- 6)

    if ds.find_u_par(3) == ds.find_u_par(4):
        print("same")
    else:
        print("not same")

    if ds.find_u_par(4) == ds.find_u_par(6):
        print("same")
    else:
        print("not same")