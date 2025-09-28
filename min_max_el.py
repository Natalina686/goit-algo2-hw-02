arr = [7, 2, 9, 4, 1]

def find_min_max(arr):
    if len(arr) == 1:
        return arr[0], arr[0]

    if len(arr) == 2:
        if arr[0] < arr[1]:
            return  arr[0],  arr[1]
        
        else:
            return  arr[1],  arr[0]

    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    return min(left_min, right_min), max(left_max, right_max)
print(find_min_max(arr))