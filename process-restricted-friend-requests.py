class DSU:

    def __init__(self, n, ban):
        self.par = list(range(n))
        self.n2set = {i: set([i]) for i in range(n)}
        self.n2ban = {i : set() for i in range(n)}
        for x, y in ban:
            self.n2ban[x].add(y)
            self.n2ban[y].add(x)
    
    def find(self, u):
        while u != self.par[u]:
            self.par[u] = self.par[self.par[u]]
            u = self.par[u]
        return u

    def union(self, u, v):
        p1, p2 = self.find(u), self.find(v)
        if p1 == p2:
            return True
        fail = False
        l1, l2 = self.n2ban[p1], self.n2ban[p2]
        fail = False
        f = l1 if len(l1) < len(l2) else l2
        s = self.n2set[p2] if len(l1) < len(l2) else self.n2set[p1]
        for x in f:
            if x in s:
                fail = True
                break
        if fail:
            return False
        if len(self.n2set[p1]) > len(self.n2set[p2]):
            p1, p2 = p2, p1
        self.par[p1] = p2
        for entry in self.n2set[p1]:
            self.n2set[p2].add(entry)
        for entry in self.n2ban[p1]:
            self.n2ban[p2].add(entry)
        return True

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        dsu = DSU(n, restrictions)
        return [dsu.union(x, y) for x, y in requests]
