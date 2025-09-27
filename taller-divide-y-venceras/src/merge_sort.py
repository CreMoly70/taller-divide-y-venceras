def merge_sort(arr, cmp):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid], cmp)
    right = merge_sort(arr[mid:], cmp)
    return merge(left, right, cmp)

def merge(left, right, cmp):
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
        if cmp(left[i], right[j]):
            res.append(left[i]); i += 1
        else:
            res.append(right[j]); j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res
