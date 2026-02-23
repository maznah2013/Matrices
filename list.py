#CREATE A 2D LIST
numbers=[[1,2,3,4,5],
         [6,7,8,9,10],
         [11,12,13,14,15],
         [16,17,18,19,20],
         [21,22,23,24,25]]

print(numbers)

#FIND THE TOTAL NUMBER OF ROWS IN THE LIST
rows=len(numbers)
print(f"the total number of rows are {rows}")

#FIND THE TOTAL NUMBERS OF COLUMNS IN THE LIST
cols=len(numbers[0])
print(f"total number of columns are {cols}")

#ACCESS VALUE FROM THE LIST
num1=numbers[2][2]
print(num1)
num2=numbers[4][1]
print(num2)