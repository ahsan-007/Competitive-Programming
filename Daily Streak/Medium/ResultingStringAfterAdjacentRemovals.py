# https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/?envType=daily-question&envId=2026-12-05

class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) in (1, ord('z') - ord('a')):
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)


print(Solution().resultingString(s = "abc"))
print(Solution().resultingString(s = "adcb"))
print(Solution().resultingString(s = "zadb"))