# https://leetcode.com/problems/second-largest-digit-in-a-string/description/?envType=daily-question&envId=2027-01-02


class Solution:
    def secondHighest(self, s: str) -> int:
        firstLargest = -1
        secondLargest = -1
        for ch in s:
            if ch.isdigit():
                dig = int(ch)

                if dig > firstLargest:
                    secondLargest, firstLargest = firstLargest, dig
                elif secondLargest < dig < firstLargest:
                    secondLargest = dig

        return secondLargest


print(Solution().secondHighest(s="dfa12321afd"))
print(Solution().secondHighest(s="abc1111"))
