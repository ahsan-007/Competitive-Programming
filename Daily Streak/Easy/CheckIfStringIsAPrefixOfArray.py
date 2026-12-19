# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/description/?envType=daily-question&envId=2026-12-19


class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        j = 0
        k = 0
        while i < len(s) and j < len(words):
            if s[i] != words[j][k]:
                return False
            k = k + 1
            if k == len(words[j]):
                j = j + 1
                k = 0
            i = i + 1
        return i == len(s) and k == 0


print(
    Solution().isPrefixString(
        s="iloveleetcode", words=["i", "love", "leetcode", "apples"]
    )
)
print(
    Solution().isPrefixString(
        s="iloveleetcode", words=["apples", "i", "love", "leetcode"]
    )
)
