matrix=[[1,2],[3,4],[5,6]]
def transposed_matrix(matrix):
    transposed=[]
    for i in range(len(matrix[0])):
        new_row=[]
        for j in range(len(matrix)):
            new_row.append(matrix[j][i])
        transposed.append(new_row)
    return transposed
result=transposed_matrix(matrix)
print(result)
        