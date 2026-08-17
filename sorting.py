def BubbleSort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
 #Driver code
arr=[5,6,10,45,11,4,26,1,2,72,8]
result =BubbleSort(arr)
print(arr)

