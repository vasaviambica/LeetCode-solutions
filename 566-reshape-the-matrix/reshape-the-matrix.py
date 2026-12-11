class Solution(object):
    def matrixReshape(self, matrix, r, c):
        m=len(matrix)
        n=len(matrix[0])
        res=[]
        arr=[]
        if m*n!=r*c:
            return matrix
        for i in range(m):
            for j in range(n):
                arr.append(matrix[i][j])
        for i in range(0,len(arr),c):
            res.append(arr[i:i+c])
        return res