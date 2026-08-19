class Solution:
    def isPalindrome(self, s: str) -> bool:
        S=""
        for c in s:
            if c.isalnum():
                S+=c.lower()
        return S==S[::-1]


        