class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        res = []
        temp = []
        for i in arr:
            if i not in res and i not in temp:
                res.append(i)
            elif i in res:
                res.remove(i)
                temp.append(i)

        if len(res)<k:
            return ""
        else:
            return res[k-1]
