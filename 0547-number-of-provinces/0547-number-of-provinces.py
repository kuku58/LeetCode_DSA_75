class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        visited = set()
        provinces = 0

        # marks every city connected to this one
        def dfs(city):
            visited.add(city)

            for other in range(len(isConnected)):
                if isConnected[city][other] == 1 and other not in visited:
                    dfs(other)

        # decides when a new province starts
        for city in range(len(isConnected)):
            if city not in visited:
                provinces += 1
                dfs(city)

        return provinces
