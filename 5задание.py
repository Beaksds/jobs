count = 0

def qsort(a):
    global count

    if len(a) <= 1:
        return a

    p = a[-1]

    left = []
    right = []

    for x in a[:-1]:
        count += 1

        if x < p:
            left.append(x)
        else:
            right.append(x)

    return qsort(left) + [p] + qsort(right)

arr = [1, 2, 3, 5, 4, 6, 7]

res = qsort(arr)

print(res)
print("Сравнений:", count)