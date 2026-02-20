def removeDupli(lis):
    n = len(lis)
    frequency = {}
    for i in range(0, n):
        frequency[lis[i]] = 0

    j = 0
    for k in frequency:
        lis[j] = k
        j += 1
    return lis

ls =[1,2,1,4,3,3,6,5,4,7,8]
print(removeDupli(ls))