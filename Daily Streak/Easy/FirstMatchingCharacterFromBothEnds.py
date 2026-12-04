# https://leetcode.com/problems/first-matching-character-from-both-ends/description/?envType=daily-question&envId=2026-12-04

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i, ch in enumerate(s):
            if ch == s[len(s) - i - 1]:
                return i
        return -1

print(Solution().firstMatchingIndex(s = "abcacbd"))
print(Solution().firstMatchingIndex(s = "abc"))
print(Solution().firstMatchingIndex(s = "abcdab"))