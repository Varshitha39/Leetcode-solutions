class Solution(object):
    def minCostConnectPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        n = len(points)

        visited = set()
        dist = [float('inf')] * n
        dist[0] = 0

        cost = 0

        for i in range(n):
            minimum = float('inf')
            u = -1

            # Find minimum distance unvisited point
            for j in range(n):
                if j not in visited and dist[j] < minimum:
                    minimum = dist[j]
                    u = j

            visited.add(u)
            cost += minimum

            # Update distances
            for v in range(n):
                if v not in visited:
                    x1, y1 = points[u]
                    x2, y2 = points[v]

                    w = abs(x1 - x2) + abs(y1 - y2)

                    if w < dist[v]:
                        dist[v] = w

        return cost