# https://leetcode.com/problems/replace-elements-in-an-array/description/?envType=daily-question&envId=2026-12-10


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        numToIndex = {num: i for i, num in enumerate(nums)}
        for op in operations:
            nums[numToIndex[op[0]]] = op[1]
            numToIndex[op[1]] = numToIndex[op[0]]
            del numToIndex[op[0]]
        return nums


print(Solution().arrayChange(nums=[1, 2, 4, 6], operations=[[1, 3], [4, 7], [6, 1]]))
print(Solution().arrayChange(nums=[1, 2], operations=[[1, 3], [2, 1], [3, 2]]))
