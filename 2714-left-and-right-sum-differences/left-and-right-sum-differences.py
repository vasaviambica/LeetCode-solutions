class Solution(object):
    def leftRightDifference(self, nums):
        total = sum(nums)
        left = 0
        ans = []
        for i in nums:
            right = total - left - i
            ans.append(abs(left - right))
            left += i
        return ans