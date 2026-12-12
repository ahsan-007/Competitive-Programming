# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/?envType=daily-question&envId=2026-12-12

from typing import List


class Solution:
    # Time: O(N)
    def maxProduct(self, nums: List[int]) -> int:
        firstAbsMax = secondAbsMax = float("-inf")
        for num in nums:
            if abs(num) > firstAbsMax:
                firstAbsMax, secondAbsMax = abs(num), firstAbsMax
            elif abs(num) > secondAbsMax:
                secondAbsMax = abs(num)
        return firstAbsMax * secondAbsMax * pow(10, 5)


print(Solution().maxProduct(nums=[-5, 7, 0]))
print(Solution().maxProduct(nums=[-4, -2, -1, -3]))
print(Solution().maxProduct(nums=[0, 10, 0]))
