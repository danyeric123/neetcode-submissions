from collections import defaultdict
from heapq import heappop, heappush

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # Straight Dijkstra's Algorithm
        edges = defaultdict(list)

        for u, v, w in times:
            edges[u].append((v,w))
        
        # we want the weight to be the heap determining
        heap = [(0,k)]
        visited = set()
        t = 0

        while heap:
            time, node = heappop(heap)

            if node in visited:
                continue
            
            visited.add(node)
            t = time

            for nei, weight in edges[node]:
                if nei not in visited:
                    heappush(heap, (time+weight, nei))
            
        # if we visited all nodes then good otherwise -1
        return t if len(visited) == n else -1