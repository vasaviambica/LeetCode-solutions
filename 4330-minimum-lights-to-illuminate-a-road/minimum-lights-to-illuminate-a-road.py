class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])
                diff[l] += 1
                diff[r + 1] -= 1
        count = 0
        cover = 0
        for i in range(n):
            cover += diff[i]
            if cover == 0:
                count += 1
                cover += 1
                r = min(n - 1, i + 2)
                diff[r + 1] -= 1
        return count