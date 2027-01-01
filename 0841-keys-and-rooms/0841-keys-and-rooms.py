class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        visited = set()

        def dfs(room):
            if room in visited:      # been here already, stop
                return
            visited.add(room)

            for key in rooms[room]:  # collect keys
                dfs(key)

        dfs(0)                       # only room 0 is open at the start

        return len(visited) == len(rooms)
