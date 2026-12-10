class Solution:
    def isPalindrome(self, s: str) -> bool:
        alp = "abcdefghijklmnopqrstuvwxyz1234567890"
        s = s.lower()
        txt = "".join(char for char in s if char in alp)
        return txt == txt[::-1]