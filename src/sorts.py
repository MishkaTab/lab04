def selection_sort(array: list[int]) -> list:

    if not isinstance(array, list):
        raise ValueError("Входное значение не является списком!")

    copy_array = array.copy()
    sorted_array = []

    while copy_array:

        try:
            minimum = min(copy_array)
        except TypeError:
            raise TypeError("Внутри переданного списка не числа!")

        sorted_array.append(minimum)
        copy_array.pop(copy_array.index(minimum))
        

    return sorted_array

def merge(array_1:list, array_2:list) -> list:

    i, j = 0, 0
    sorted_array = []

    for _ in range(len(array_1)+ len(array_2)):

        if i > len(array_1) - 1:
            return sorted_array + array_2[j:]
        if j > len(array_2) - 1:
            return sorted_array + array_1[i:]

        
        if array_1[i] <= array_2[j]:
            sorted_array.append(array_1[i])
            i += 1
        else:
            sorted_array.append(array_2[j])
            j += 1

    return sorted_array


    

def merge_sort(array: list) -> list:

    if len(array) <= 1:
        return array

    i = len(array)// 2 

    return merge(merge_sort(array[:i]), merge_sort(array[i:]))



# print(merge_sort(list(map(int, input().split()))))
