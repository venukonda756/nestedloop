#Print multiplication tables from 1 to 10 using nested loop
for i in range(1,11):
    print("Table of",i)
    for j in range(1,11):
        print(i,"x",j,"=",i*j)
    print()

#Add two 2D lists(matrices) element by element
matrix1=[[1,2,3],
         [4,5,6]
         ]
matrix2=[[7,8,9,],
         [1,2,3]
         ]
result=[]
for i in range(len(matrix1)):
    row=[]
    for j in range(len(matrix1[i])):
        row.append(matrix1[i][j]+matrix2[i][j])
    result.append(row)
print(result)

#Count even and odd numers inn a nested list
numbers=[[1,2,3],
         [4,5,6,],
         [7,8,9]
         ]
even=0
odd=0
for row in numbers:
    for num in row:
        if num%2==0:
            even+=1
        else:
            odd+=1
print("Even numbers:", even)
print("Odd numbers:", odd)

#print all prime numbers between 2 and 50
for num in range(2,51):
    is_prime=True
    for i in range(2,num):
        if num% i==0:
            is_prime=False
            break
    if is_prime:
        print(num)


# compare two strings and prinnt commom characters
string1="hello"
string2="world"
common=""
for char1 in string1:
    for char2 in string2:
        if char1==char2 and char1 not in common:
            common+=char1
print("Common characters:",common)

#count vowels in each word fromm a list
words=["apple","banana","orange"]
vowels="aeiou"
for word in words:
    count=0
    for letter in word:
        if letter.lower() in vowels:
            count+=1
    print(word,"=",count)

#Find all common elements between two lists
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

for i in list1:
    for j in list2:
        if i == j:
            print(i)


#calculate sum of elements in each row of a 2D list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:
    total = 0

    for num in row:
        total += num

    print("Row sum:", total)