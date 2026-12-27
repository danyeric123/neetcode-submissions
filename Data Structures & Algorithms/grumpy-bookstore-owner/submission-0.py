class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        # The number of satisfied does not get counted in the window
        # since we want the max window of minutes
        # but when he is not grumpy is still going to count either way

        # There is a base satsified and then the window that we flip
        l = 0

        max_satisfied = window = satisfied = 0

        for r in range(len(customers)):
            if grumpy[r]:
                window += customers[r]
            else:
                satisfied += customers[r]
            if r - l + 1 > minutes:
                if grumpy[l]:
                    window -= customers[l]
                l += 1
            max_satisfied = max(max_satisfied, window)
        
        return satisfied + max_satisfied