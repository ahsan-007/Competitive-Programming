# https://leetcode.com/problems/replace-all-digits-with-characters/description/?envType=daily-question&envId=2026-12-13


class Solution:
    def replaceDigits(self, s: str) -> str:
        replaced = ""
        for i, ch in enumerate(s):
            if i % 2 == 0:
                replaced += ch
            else:
                replaced += chr(ord("a") + ((ord(s[i - 1]) - ord("a")) + int(ch)) % 26)
        return replaced


print(Solution().replaceDigits(s="a1c1e1"))
print(Solution().replaceDigits(s="a1b2c3d4e"))
