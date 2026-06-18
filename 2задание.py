import random

def split(a, l, r):
    p = random.randrange(l, r + 1)
    a[p], a[r] = a[r], a[p]

    x = a[r]
    k = l - 1

    for i in range(l, r):
        if a[i] <= x:
            k += 1
            a[k], a[i] = a[i], a[k]

    a[k + 1], a[r] = a[r], a[k + 1]
    return k + 1

def qs(a, l, r):
    if l < r:
        m = split(a, l, r)
        qs(a, l, m - 1)
        qs(a, m + 1, r)

arr = [4, 1, 7, 3, 6, 2, 5]
qs(arr, 0, len(arr) - 1)
print(arr)