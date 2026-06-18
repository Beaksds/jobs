def qsort(arr):
    if len(arr) < 2:
        return arr

    p = arr[0][0]

    less = [x for x in arr if x[0] < p]
    equal = [x for x in arr if x[0] == p]
    greater = [x for x in arr if x[0] > p]

    return qsort(less) + equal + qsort(greater)

data = [
    (5, "A"),
    (3, "B"),
    (5, "C"),
    (2, "D"),
    (5, "E")
]

print(qsort(data))