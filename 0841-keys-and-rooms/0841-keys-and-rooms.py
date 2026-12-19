class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        q=[]
        visited=[]
        q.append(0)
        visited.append(0)
        while q:
            data=q.pop(0)
            for i in rooms[data]:
                if i not in visited:
                    visited.append(i)
                    q.append(i)
        return len(visited)==len(rooms)