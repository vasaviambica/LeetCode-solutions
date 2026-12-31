class Solution(object):
    def subarraysDivByK(self, nums, k):
        count = 0
        total = 0
        d = {0: 1}
        for i in nums:
            total += i
            r = total % k
            if r in d:
                count += d[r]
            d[r] = d.get(r, 0) + 1
        return count