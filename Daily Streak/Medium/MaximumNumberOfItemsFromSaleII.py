# https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/description/?envType=daily-question&envId=2026-11-28

from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        items.sort(key=lambda x: x[1])
        mx = max(factor for factor, _ in items)
        freq = [0] * (mx + 1)
        for factor, _ in items:
            freq[factor] += 1
        for i in range(1, mx + 1):
            if freq[i] > 0:
                for j in range(i * 2, mx + 1, i):
                    freq[i] += freq[j]

        mn = items[0][1]
        ans = 0
        for factor, price in items:
            if price > mn * 2:
                break
            cnt = freq[factor] - 1
            take = min(cnt, budget // price)
            ans += take * 2
            budget -= take * price
        ans += budget // mn
        return ans

print(Solution().maximumSaleItems(items = [[1,6],[2,4],[3,5]], budget = 19))
print(Solution().maximumSaleItems([[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]], budget = 35))