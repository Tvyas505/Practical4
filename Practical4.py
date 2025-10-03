def max_subarray_sum(arr, low, high, constraint):
    if low == high:
        if arr[low] <= constraint:
            return arr[low], [arr[low]]
        else:
            return float('-inf'), None

    mid = (low + high) // 2
    left_sum, left_subarray = max_subarray_sum(arr, low, mid, constraint)
    right_sum, right_subarray = max_subarray_sum(arr, mid + 1, high, constraint)
    cross_sum, cross_subarray = max_crossing_sum(arr, low, mid, high, constraint)

    max_val = max(left_sum, right_sum, cross_sum)
    if max_val == left_sum:
        return left_sum, left_subarray
    elif max_val == right_sum:
        return right_sum, right_subarray
    else:
        return cross_sum, cross_subarray

def max_crossing_sum(arr, low, mid, high, constraint):
    max_left = float('-inf')
    sum_ = 0
    left_part = None
    for i in range(mid, low - 1, -1):
        sum_ += arr[i]
        if sum_ <= constraint and sum_ > max_left:
            max_left = sum_
            left_part = arr[i:mid + 1]

    max_right = float('-inf')
    sum_ = 0
    right_part = None
    for j in range(mid + 1, high + 1):
        sum_ += arr[j]
        if sum_ <= constraint and sum_ > max_right:
            max_right = sum_
            right_part = arr[mid + 1:j + 1]

    if max_left == float('-inf') and max_right == float('-inf'):
        return float('-inf'), None
    elif max_left == float('-inf'):
        return max_right, right_part
    elif max_right == float('-inf'):
        return max_left, left_part

    cross = max_left + max_right
    if cross <= constraint:
        return cross, left_part + right_part
    else:
        if max_left >= max_right:
            return max_left, left_part
        else:
            return max_right, right_part

def find_max_subarray(arr, constraint):
    if not arr or constraint <= 0:
        return None, 0
    max_sum, subarray = max_subarray_sum(arr, 0, len(arr) - 1, constraint)
    if max_sum == float('-inf'):
        return None, 0
    return subarray, max_sum

test_cases = [
    ([2, 1, 3, 4], 5),
    ([2, 2, 2, 2], 4),
    ([1, 5, 2, 3], 5),
    ([6, 7, 8], 5),
    ([1, 2, 3, 2, 1], 5),
    ([1, 1, 1, 1, 1], 4),
    ([4, 2, 3, 1], 5),
    ([], 10),
    ([1, 2, 3], 0),
    (list(range(1, 100001)), 10**9),
]

for i, (arr, c) in enumerate(test_cases, 1):
    subarray, s = find_max_subarray(arr, c)
    print(f"Test-{i}: Best Subarray = {subarray}, Sum = {s}")
