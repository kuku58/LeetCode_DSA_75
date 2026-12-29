class Solution(object):
    def transpose(self, matrix):
        transposed = []
        columns = []

        for col in range(len(matrix[0])):
            for row in range(len(matrix)):
                columns.append(matrix[row][col])
            
            transposed.append(columns)
            columns = []
        return transposed
