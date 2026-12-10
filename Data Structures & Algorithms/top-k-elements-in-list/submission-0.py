from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        counts_sort = dict(counts.most_common())
        key = list(counts_sort.keys())
        ans = []
        for i in range(k):
            ans.append(key[i])
        return ans