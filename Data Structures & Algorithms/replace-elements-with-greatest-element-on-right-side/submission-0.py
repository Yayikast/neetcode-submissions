class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = []
        while len(arr) > 1:
            arr.pop(0)
            ans.append(max(arr))
        ans.append(-1)
        return ans