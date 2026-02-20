def find_all_subarrays(arr):
    subarrays = []
    n = len(arr)
    
    for st in range(n):
        for end in range(st + 1, n + 1):
            subarrays.append(arr[st:end])
    
    return subarrays

array = [1, 2, 3]
result = find_all_subarrays(array)
print("All subarrays:", result)