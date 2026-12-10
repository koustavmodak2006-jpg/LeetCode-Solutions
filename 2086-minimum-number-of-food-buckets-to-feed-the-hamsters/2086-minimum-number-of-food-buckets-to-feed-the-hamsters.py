class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        res = 0
        n = len(hamsters)

        for i in range(n):
            if hamsters[i] == "H":

                # Already served by left bucket
                if i > 0 and hamsters[i - 1] == "B":
                    continue

                # Place bucket on right
                if i + 1 < n and hamsters[i + 1] == ".":
                    hamsters[i + 1] = "B"
                    res += 1

                # Place bucket on left
                elif i > 0 and hamsters[i - 1] == ".":
                    hamsters[i - 1] = "B"
                    res += 1

                else:
                    return -1

        return res