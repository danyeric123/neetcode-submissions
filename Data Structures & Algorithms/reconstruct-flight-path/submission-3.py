from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        airports = defaultdict(list)
        # Sort in reverse so pop() from the end gives the smallest destination
        # since we want to get the last stop and work backwards
        for src, dst in sorted(tickets, reverse=True):
            airports[src].append(dst)

        # We build the route backwards, the last airport
        # gets added first
        route = []

        def dfs(dep: str) -> None:
            # keep flying out of this airport as long as
            # we still have unused tickets from it
            while airports[dep]:
                # use up the ticket so we never take
                # it again, no need to put it back
                child = airports[dep].pop()
                dfs(child)
            # if we get here we are stuck, meaning every ticket
            # out of here is used, so this airport's spot in
            # the itinerary is final
            route.append(dep)

        dfs("JFK")

        # We added airports from the end of the trip back
        # to the start so flip it
        return route[::-1]