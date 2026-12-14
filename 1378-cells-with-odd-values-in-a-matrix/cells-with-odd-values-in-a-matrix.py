class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        mat = [[0] * n for _ in range(m)]
        for i, j in indices:
            for x in range(n):
                mat[i][x] += 1
            for x in range(m):
                mat[x][j] += 1
        c = 0
        for i in range(m):
            for j in range(n):
                if mat[i][j] % 2 != 0:
                    c += 1
        return c