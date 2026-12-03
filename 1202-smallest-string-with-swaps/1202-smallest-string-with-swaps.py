from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x
            
        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_y] = root_x
        
     
        for u, v in pairs:
            union(u, v)
            
        
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch
                
        return "".join(res)