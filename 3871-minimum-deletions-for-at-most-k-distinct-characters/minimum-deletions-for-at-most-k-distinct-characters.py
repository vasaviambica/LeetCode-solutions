class Solution(object):
    def minDeletion(self, s, k):
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        a=sorted(freq.values(),reverse=True)
        return sum(a[k:])