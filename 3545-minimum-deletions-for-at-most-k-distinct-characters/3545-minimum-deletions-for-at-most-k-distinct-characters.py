class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        distinct = len(freq)
        if distinct <= k:
            return 0

        # Sort counts ascending so we remove the rarest characters first
        counts = sorted(freq.values())
        deletions_needed = distinct - k
        return sum(counts[:deletions_needed])

