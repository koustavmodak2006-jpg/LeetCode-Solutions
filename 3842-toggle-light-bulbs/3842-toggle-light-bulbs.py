class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = []
        for bulb in bulbs:
            if bulb not in res:
                res.append(bulb)
            else:
                res.remove(bulb)
        return sorted(res)