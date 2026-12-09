# https://leetcode.com/problems/match-substring-after-replacement/description/?envType=daily-question&envId=2026-12-09

from collections import defaultdict
from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n = len(s)
        m = len(sub)
        mapping = defaultdict(set)
        for p in mappings:
            mapping[p[0]].add(p[1])
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    break
                if j == m - 1:
                    return True
        return False


print(
    Solution().matchReplacement(
        s="fool3e7bar", sub="leet", mappings=[["e", "3"], ["t", "7"], ["t", "8"]]
    )
)
print(Solution().matchReplacement(s="fooleetbar", sub="f00l", mappings=[["o", "0"]]))
print(
    Solution().matchReplacement(
        s="Fool33tbaR",
        sub="leetd",
        mappings=[["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
    )
)
