# https://leetcode.com/problems/bulb-switcher/description/?envType=daily-question&envId=2026-12-24

from math import sqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))


print(Solution().bulbSwitch(n=3))
