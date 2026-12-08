# https://leetcode.com/problems/minimum-average-difference/description/?envType=daily-question&envId=2026-12-08


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        leftSum = 0
        rightSum = sum(nums)
        minInd = -1
        minDiff = float("+inf")
        for i, num in enumerate(nums):
            leftSum = leftSum + num
            rightSum = rightSum - num
            diff = abs(
                leftSum // (i + 1)
                - (rightSum // (len(nums) - i - 1) if rightSum else 0)
            )
            if diff < minDiff:
                minInd = i
                minDiff = diff
        return minInd


print(Solution().minimumAverageDifference(nums=[2, 5, 3, 9, 5, 3]))
print(Solution().minimumAverageDifference(nums=[0]))
