class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        for ch in t:
            if s != "" and ch == s[0]:
                s = s[1:]
        return s == ""