arr = [10, 5, 13, 8, 2]

for i in range(1, len(arr)):
    value = arr[i]
    j = i - 1
    while j >= 0 and value < arr[j]:
        arr[j + 1] = arr[j]
        j -= 1
        arr[j+1] = value

print("Sorted array: ")
for i in range(len(arr)):
    print("%d" %arr[i], end = " ")