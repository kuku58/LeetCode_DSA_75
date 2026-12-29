class Solution(object):
    def rotate(self, matrix):
        n = len(matrix)-1
        loop = len(matrix)//2
        

        for row in range(len(matrix)):
            for col in range(row, len(matrix[0])):
                temp = matrix[col][row]
                matrix[col][row] = matrix[row][col]
                matrix[row][col] = temp
            
        for row in range(loop):
            for col in range(len(matrix[0])):
                temp = matrix[col][n-row ]
                matrix[col][n-row]= matrix[col][row]
                matrix[col][row] = temp


        
        return matrix
