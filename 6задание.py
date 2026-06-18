def quick3(arr):
    if len(arr) <= 1:
        return arr

    p = arr[0]

    less = []
    equal = []
    more = []

    for x in arr:
        if x < p:
            less.append(x)
        elif x > p:
            more.append(x)
        else:
            equal.append(x)

    return quick3(less) + equal + quick3(more)

arr = [5, 3, 5, 5, 2, 5, 1, 5, 4]

print(quick3(arr))
