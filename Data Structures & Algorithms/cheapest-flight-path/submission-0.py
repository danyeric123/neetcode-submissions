class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        # This is Djikstra's algorithm with a twist
        adj_list = defaultdict(list)

        for s, d, p in flights:
            adj_list[s].append((d,p))
        
        visited = {} # use a dict since you want to find path with least stops
        # Then we have a heap with cost and then stops so that least cost comes
        # first and then in ties of cost we have least stops
        min_heap = [(0, 0, src)]

        while min_heap:
            cost, stops, node = heapq.heappop(min_heap)

            if node == dst and stops - 1 <= k:
                return cost
            
            if node not in visited or visited[node] > stops:
                # didn't visit or if it is too many stops skip
                visited[node] = stops

                for nei, price in adj_list[node]:
                    heapq.heappush(min_heap, (price+cost, stops+1, nei))
        
        # if we never return then we can't make it to destination
        return -1