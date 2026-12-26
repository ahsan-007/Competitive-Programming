# https://leetcode.com/problems/toggle-light-bulbs/description/?envType=daily-question&envId=2026-12-26


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        status = {}
        for bulb in bulbs:
            status[bulb] = not status.get(bulb, False)
        return sorted([bulb for bulb in status if status[bulb]])


print(Solution().toggleLightBulbs(bulbs=[10, 30, 20, 10]))
print(Solution().toggleLightBulbs(bulbs=[100, 100]))
