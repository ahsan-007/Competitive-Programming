# https://leetcode.com/problems/total-appeal-of-a-string/description/?envType=daily-question&envId=2026-12-23


class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        total = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            total += i - last[c]
            ans += total
            last[c] = i
        return ans


print(Solution().appealSum(s="abbca"))
print(Solution().appealSum(s="code"))
