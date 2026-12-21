from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)
        # Sort in reverse so pop() from the end gives the smallest destination
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        route = []

        def visit(airport: str) -> None:
            while graph[airport]:
                visit(graph[airport].pop())
            route.append(airport)  # add only after all outgoing edges are used

        visit("JFK")
        return route[::-1]