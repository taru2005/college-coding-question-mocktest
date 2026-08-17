def find_missing_number(arr):
    n = len(arr)
    total_elements = n + 1
    expected_sum = (total_elements * (total_elements + 1)) // 2
    actual_sum = sum(arr)
    return expected_sum - actual_sum


if __name__ == "__main__":
    try:
        user_input = input()
        arr = list(map(int, user_input.split()))
        
        if arr:
            result = find_missing_number(arr)
            print(result)
            
    except ValueError:
        pass
