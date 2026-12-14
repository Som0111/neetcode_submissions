class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        parent = list(range(n))
        def find(x):
            while parent[x] != x:
                parent[x]=parent[parent[x]]
                x= parent[x]
            return x

        def union(a,b):
            ra,rb = find(a),find(b)
            if ra == rb:
                return False
            parent[rb]=ra
            return True
    
        for a, b in edges:                   # Bug 3 fixed: process every edge
            if not union(a, b):
                return False
        return True