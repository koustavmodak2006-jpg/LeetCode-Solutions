class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ""
        n = len(s)
        for i in range(0,len(s),2):
            res += s[i]
            if i+1 < n:
                res += chr(ord(s[i]) + int(s[i+1]))
        return res