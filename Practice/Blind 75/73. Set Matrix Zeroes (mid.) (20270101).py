class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])
        '''
        # Space O(mn)
        status = [[0] * n for _ in range(m)]

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == 0:
                    status[i][j] = 1
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if status[i][j] == 1:
                    for k in range(len(matrix)):
                        matrix[k][j] = 0
                    for l in range(len(matrix[i])):
                        matrix[i][l] = 0
        '''
        # Space O(m+n)
        status = [0] * (m+n)
        # Fromer m store which row need to be replaced, while later n stores which column should do that
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == 0:
                    status[i] = 1
                    status[m+j]=1
        for i in range(0,m):
            if status[i] == 1:
                for j in range(len(matrix[i])):
                    matrix[i][j] = 0
        for i in range(m,m + n):
            if status[i] == 1:
                for j in range(m):
                    matrix[j][i - m] = 0
