# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/description/?envType=daily-question&envId=2026-12-22

from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord("a")] += 1
        freq = sorted((count for count in freq), reverse=True)
        return sum(freq[k:])

    # one-=liner
    def minDeletionV2(self, s: str, k: int) -> int:
        return sum(sorted(Counter(s).values(), reverse=True)[k:])


print(Solution().minDeletion(s="abc", k=2))
print(Solution().minDeletion(s="aabb", k=2))
print(Solution().minDeletion(s="yyyzz", k=1))

print("-" * 100)

print(Solution().minDeletionV2(s="abc", k=2))
print(Solution().minDeletionV2(s="aabb", k=2))
print(Solution().minDeletionV2(s="yyyzz", k=1))
