def find_smallest(arr):
    smallest = arr[0]
    for num in arr[1:]:
        if num < smallest:
            smallest = num
    return smallest

if __name__ == "__main__":
    arr = [12, 3, 45, 1, 34]
    print("Smallest element in the array is", find_smallest(arr))
