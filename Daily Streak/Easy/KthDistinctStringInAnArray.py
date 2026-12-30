# https://leetcode.com/problems/kth-distinct-string-in-an-array/description/?envType=daily-question&envId=2026-12-30


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distinctSrings = {}
        for s in arr:
            if s not in distinctSrings:
                distinctSrings[s] = True
            elif distinctSrings[s] == True:
                distinctSrings[s] = False

        count = 0
        for s in arr:
            if distinctSrings[s]:
                count += 1
                if count == k:
                    return s
        return ""


print(Solution().kthDistinct(arr=["d", "b", "c", "b", "c", "a"], k=2))
print(Solution().kthDistinct(arr=["aaa", "aa", "a"], k=1))
print(Solution().kthDistinct(arr=["a", "b", "a"], k=3))
