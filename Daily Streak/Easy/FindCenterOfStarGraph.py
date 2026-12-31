# https://leetcode.com/problems/find-center-of-star-graph/description/?envType=daily-question&envId=2026-12-31


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        edgeCount = {}
        for edge in edges:
            edgeCount[edge[0]] = edgeCount.get(edge[0], 0) + 1
            edgeCount[edge[1]] = edgeCount.get(edge[1], 0) + 1

        n = len(edgeCount.keys())
        for edge, count in edgeCount.items():
            if count == n - 1:
                return edge

        return -1

    def findCenterV2(self, edges: list[list[int]]) -> int:
        return (
            edges[0][0]
            if (edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1])
            else edges[0][1]
        )


print(Solution().findCenter(edges=[[1, 2], [2, 3], [4, 2]]))
print(Solution().findCenter(edges=[[1, 2], [5, 1], [1, 3], [1, 4]]))

print("-" * 100)

print(Solution().findCenter(edges=[[1, 2], [2, 3], [4, 2]]))
print(Solution().findCenter(edges=[[1, 2], [5, 1], [1, 3], [1, 4]]))
