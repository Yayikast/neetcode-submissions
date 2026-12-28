class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0
        for ch in t:
            if ch == s[0]:
                s = s[1:]
        return s == ""