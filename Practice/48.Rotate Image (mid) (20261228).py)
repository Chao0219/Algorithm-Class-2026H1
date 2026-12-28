class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        # transpose + inverse left and right
        k = 0
        # transpose
        for i in range(n):
            for j in range(n-1,i,-1):
                k = matrix[i][j]
                matrix[i][j]=matrix[j][i]
                matrix[j][i]=k
        # inverse left and right
        for i in range(0,n):
            for j in range(n//2):
                k = matrix[i][j]
                matrix[i][j]=matrix[i][n-1-j]
                matrix[i][n-1-j]=k
