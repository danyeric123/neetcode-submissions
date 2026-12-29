from heapq import heappop, heappush, heapify

class SeatManager:

    """
    The simplest approach would be to just keep track of unreserved
    and push and pop from heap

    You can optimize for some cases by keeping track of "next seat"
    for a subset of cases
    """

    def __init__(self, n: int):
        self.next_seat = 1
        self.n = n
        self.seats = []

    def reserve(self) -> int:
        # if len(self.seats) == self.n:
        #     return -1
        
        if self.seats:
            return heappop(self.seats)
        
        seat = self.next_seat
        self.next_seat += 1
        return seat
        

    def unreserve(self, seatNumber: int) -> None:
        # if seatNumber - 1 >= self.n: return

        heappush(self.seats, seatNumber)
        


# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)