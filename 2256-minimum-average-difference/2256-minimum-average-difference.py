class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        ans = float("inf")
        index = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_sum = total - left_sum
            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = right_sum // right_count

            diff = abs(left_avg - right_avg)

            if diff < ans:
                ans = diff
                index = i

        return index