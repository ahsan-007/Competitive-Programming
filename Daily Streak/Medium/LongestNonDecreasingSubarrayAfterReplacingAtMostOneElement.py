# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/description/?envType=daily-question&envId=2026-12-16

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        maxCount, pre = 1, 0
        l = 0
        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            length = r - l + 1
            maxCount = max(maxCount, min(n, length + 1))
            if l > 0 and (
                pre == 1
                or length == 1
                or nums[l - 2] <= nums[l]
                or nums[l - 1] <= nums[l + 1]
            ):
                maxCount = max(maxCount, pre + length)
            pre = length
            l = r + 1
        return maxCount


print(Solution().longestSubarray(nums=[1, 2, 3, 1, 2]))
print(Solution().longestSubarray(nums=[2, 2, 2, 2, 2]))
print(
    Solution().longestSubarray(
        nums=[
            999999999,
            -999999999,
            500000000,
            -500000000,
            250000000,
            -250000000,
            0,
            999999999,
            -500000000,
        ]
    )
)
