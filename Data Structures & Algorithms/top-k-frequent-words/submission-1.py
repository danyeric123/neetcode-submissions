from heapq import heapify, heappop

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        counts = defaultdict(int)

        for word in words:
            counts[word] += 1
        

        counts = [(-count, word) for word, count in counts.items()]
        heapify(counts)

        return [heappop(counts)[1] for _ in range(k) ]