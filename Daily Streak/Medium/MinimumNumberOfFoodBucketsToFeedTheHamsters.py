# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/description/?envType=daily-question&envId=2026-12-07

class Solution:
    # Time: O(N)
    def minimumBuckets(self, hamsters: str) -> int:
        cake = False
        count = 0
        for i, ch in enumerate(hamsters):
            if ch == 'H':
                if cake:
                    cake = False
                else:
                    if i + 1 < len(hamsters) and hamsters[i + 1] == '.':
                        count += 1
                        cake = True
                    elif i > 0 and hamsters[i - 1] == '.':
                        count += 1
                    else:
                        return -1
            elif cake and i > 0 and hamsters[i - 1] == '.':
                cake = False
        return count

print(Solution().minimumBuckets(hamsters = "H..H"))
print(Solution().minimumBuckets(hamsters = ".H.H."))
print(Solution().minimumBuckets(hamsters = ".HHH."))