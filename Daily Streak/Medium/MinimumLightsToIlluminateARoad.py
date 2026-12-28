# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/description/?envType=daily-question&envId=2026-12-28


class Solution:
    def minLights(self, lights: list[int]) -> int:
        stack = []
        forwardLight = 0
        for i, light in enumerate(lights):
            if light == 0:
                if forwardLight:
                    forwardLight = forwardLight - 1
                else:
                    stack.append(i)
            else:
                while stack and stack[-1] >= i - light:
                    stack.pop()

                forwardLight = max(forwardLight - 1, light)

        if len(stack) <= 1:
            return len(stack)

        i = 0
        count = 0
        while i < len(stack):
            count += 1
            i = i + 1
            if i < len(stack) and stack[i] - 1 == stack[i - 1]:
                i = i + 1
                if i < len(stack) and stack[i] - 1 == stack[i - 1]:
                    i = i + 1
            elif i < len(stack) and stack[i] - 2 == stack[i - 1]:
                i = i + 1
        return count


print(Solution().minLights(lights=[0, 0, 0, 0]))
print(Solution().minLights(lights=[0, 0, 0, 2, 0]))
print(Solution().minLights(lights=[0, 0, 0]))
print(Solution().minLights(lights=[3, 0, 0, 5, 0, 0, 1, 0, 0, 0]))
print(Solution().minLights(lights=[0, 0, 0, 0, 0, 0, 0, 0]))
