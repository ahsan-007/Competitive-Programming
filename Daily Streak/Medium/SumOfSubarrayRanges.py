# https://leetcode.com/problems/sum-of-subarray-ranges/description/?envType=daily-question&envId=2026-12-20


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        totalSum = 0
        for i in range(len(nums)):
            minEle = nums[i]
            maxEle = nums[i]
            totalSum += maxEle - minEle
            for j in range(i + 1, len(nums)):
                if nums[j] > maxEle:
                    maxEle = nums[j]
                elif nums[j] < minEle:
                    minEle = nums[j]
                totalSum += maxEle - minEle
        return totalSum


print(Solution().subArrayRanges(nums=[1, 2, 3]))
print(Solution().subArrayRanges(nums=[1, 3, 3]))
print(Solution().subArrayRanges(nums=[4, -2, -3, 4, 1]))
