#ADDITION OF TWO MATRICES
matrix1=[[3,2,5], [2,1,5], [1,4,2]]
matrix2=[[1,5,4], [4,2,3], [1,3,2]]
additon=[]
for i in range(len(matrix1)):
    row=[]
    for j in range(len(matrix1[0])):
        add=matrix1[i][j]+matrix2[i][j]
        row.append(add)
    additon.append(row)
    
print("The addition of the values are")
print(additon)