from heapq import heappop, heappush

class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        adj_list = defaultdict(list)

        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i+1, len(points)):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1-y2)
                adj_list[i].append((dist, j))
                adj_list[j].append((dist, i))
        
        # Prim's
        # Grab the unvisited neighbor with the minimum cost]
        # the time complexity is N^2 * logN
        # N^2 for vertices with all edges and logN for Heap
        heap = [(0,0)]
        visited = set()
        res = 0

        # we need to visit all points
        while len(visited) < len(points):
            cost, idx = heappop(heap)

            # There can be duplicate times we push
            # a point but if we already got the optimal
            # of this point but it is less than others points
            # we haven't just skip it
            if idx in visited: continue

            res += cost
            visited.add(idx)

            for nei_cost, nei in adj_list[idx]:
                # skip if you already visited
                if nei in visited: continue

                heappush(heap, (nei_cost, nei))
        
        return res