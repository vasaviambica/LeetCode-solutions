class Solution(object):
    def mergeAlternately(self, word1, word2):
        w=""
        i=0
        while i<len(word1) and i<len(word2):
            w+=word1[i]+word2[i]
            i+=1
        return w+word1[i:]+word2[i:]