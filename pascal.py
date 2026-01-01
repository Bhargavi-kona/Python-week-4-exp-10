n = 6
oldrow = [1]
for i in range(n):
    print(" " * (n - i), end="")
    for num in oldrow:
        print(num, end=" ")
    print() 
    newrow = [1]
    for j in range(len(oldrow) - 1):
        newrow.append(oldrow[j] + oldrow[j + 1])
    newrow.append(1)
    oldrow = newrow
