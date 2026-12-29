class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res = []
        temp = []
        def recursion(start, remaining):
            if remaining == 0:
                res.append(temp.copy())
                return

            for i in range(start, len(candidates)):

                if i > start and candidates[i] == candidates[i - 1]:# Skip duplicate combinations
                    continue

                if candidates[i] > remaining:# No need to check further (array is sorted)
                    break
                temp.append(candidates[i])

                recursion(i + 1, remaining - candidates[i])# Move to next index (each element used once)
                temp.pop()# Backtracking
        recursion(0, target)
        return res