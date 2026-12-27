# https://leetcode.com/problems/traffic-signal-color/description/?envType=daily-question&envId=2026-12-27


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"


print(Solution().trafficSignal(timer=0))
print(Solution().trafficSignal(timer=30))
print(Solution().trafficSignal(timer=60))
print(Solution().trafficSignal(timer=100))
print(Solution().trafficSignal(timer=20))
