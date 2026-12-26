class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = set()
        for bulb in bulbs:
            if bulb not in res:
                res.add(bulb)
            else:
                res.remove(bulb)
        return sorted(list(res))