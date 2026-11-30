class Solution:
    def addDigits(self, num: int) -> int:
        num=str(num)
        while len(num) > 1:
            sum = 0
            for i in num:
                sum+=int(i)
            num=str(sum)
        return int(num)