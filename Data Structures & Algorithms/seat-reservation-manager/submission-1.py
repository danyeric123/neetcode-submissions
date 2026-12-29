from heapq import heappop, heappush, heapify

class SeatManager:

    """
    The simplest approach would be to just keep track of unreserved
    and push and pop from heap
    """

    def __init__(self, n: int):
        self.n = n
        self.seats = [i for i in range(1, n+1)]
        # heapify(self.seats)

    def reserve(self) -> int:
        if len(self.seats) == 0:
            return -1
        
        return heappop(self.seats)
        

    def unreserve(self, seatNumber: int) -> None:
        if seatNumber - 1 >= self.n: return

        heappush(self.seats, seatNumber)
        


# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)