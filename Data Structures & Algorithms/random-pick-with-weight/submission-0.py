class Solution:

    def __init__(self, w: list[int]):
        # Use prefix sum to see the distribution
        self.prefix_sums = []
        curr_sum = 0

        for weight in w:
            curr_sum += weight
            self.prefix_sums.append(curr_sum)
        
        self.total_sum = curr_sum

    def pickIndex(self) -> int:
        # Target is the random number is the spread
        target = random.random() * self.total_sum

        l, r = 0, len(self.prefix_sums) - 1

        while l < r:
            mid = (l + r) // 2

            if self.prefix_sums[mid] == target:
                return mid
            if self.prefix_sums[mid] < target:
                # target above range so we want to look
                # higher
                l = mid + 1
            else:
                r = mid
        
        # we return left since the range is [left, right) so 
        # right is the boundary 
        return l
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()