class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp = ""

        for word in words:
            temp += word

            if temp == s:
                return True

            if len(temp) > len(s) or not s.startswith(temp):
                return False

        return False