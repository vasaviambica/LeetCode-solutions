class Solution(object):
    def countNegatives(self, grid):
        c=0
        for j in range(len(grid)):
            for i in range(len(grid[j])):
                if grid[j][i]<0:
                    c+=1
        return c
