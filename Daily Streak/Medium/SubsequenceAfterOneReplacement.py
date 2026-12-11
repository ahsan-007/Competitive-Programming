# https://leetcode.com/problems/subsequence-after-one-replacement/description/?envType=daily-question&envId=2026-12-11


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t):
            return False

        a = 0
        b = 0

        for ch in t:
            b = max(a + 1, b + 1 if b < n and ch == s[b] else b)

            if a < n and ch == s[a]:
                a += 1

        return b >= n


print(Solution().canMakeSubsequence(s="cat", t="chat"))
print(Solution().canMakeSubsequence(s="plane", t="apple"))
print(Solution().canMakeSubsequence(s="qo", t="npnmq"))
print(Solution().canMakeSubsequence(s="zz", t="zyayb"))
