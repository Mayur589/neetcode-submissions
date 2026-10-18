class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjMap = {i : [] for i in range(n)}

        for par, nex in edges:
            adjMap[par].append(nex)
            adjMap[nex].append(par)
        
        components = 0

        visited = set()

        def dfs(node):
            if (node in visited): return

            visited.add(node)

            for child in adjMap[node]:
                if child in visited: continue
                dfs(child)
            
        
        for i in range(n):
            if i not in visited:
                components += 1
                dfs(i)
        
        return components


