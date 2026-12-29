class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        count = 0
        m = len(flowerbed)
        for i in range(m):
            if flowerbed[i] == 0:
                left = (i == 0 or flowerbed[i-1] == 0)
                right = (i == m-1 or flowerbed[i+1] == 0)
                if left and right:
                    flowerbed[i] = 1
                    count += 1
        return count >= n