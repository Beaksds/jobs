def med(a, b, c):
    return sorted([a, b, c])[1]

def qsort(arr):
    if len(arr) <= 1:
        return arr

    x = med(arr[0], arr[len(arr)//2], arr[-1])

    left = []
    right = []
    center = []

    for i in arr:
        if i < x:
            left.append(i)
        elif i > x:
            right.append(i)
        else:
            center.append(i)

    return qsort(left) + center + qsort(right)

arr = [4, 7, 1, 9, 2, 8, 3, 6, 5]
print(qsort(arr))
