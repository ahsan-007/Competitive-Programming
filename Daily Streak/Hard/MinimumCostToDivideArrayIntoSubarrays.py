# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/description/?envType=daily-question&envId=2026-12-18

from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        f = [0] * (n + 1)
        for i in range(1, n + 1):
            f[i] = min(
                f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j]) for j in range(i)
            )
        return f[n]


print(Solution().minimumCost(nums=[3, 1, 4], cost=[4, 6, 6], k=1))
print(
    Solution().minimumCost(
        nums=[4, 8, 5, 1, 14, 2, 2, 12, 1], cost=[7, 2, 8, 4, 2, 2, 1, 1, 2], k=7
    )
)
