'''Names search'''


def get_names(file_path):
    '''Reads names from file and returns list of tuples with all names and their count.'''
    names = []
    with open(file_path, mode='r', encoding='utf-8') as f:
        f.readline()
        for line in f:
            name, num = line.strip().split()
            num = int(num[1:-1])
            names.append((name, num))
    return names


def merge_sort_names(names, key):
    '''Returns list of tuples (name, count) sorted in ascending order
    by key-indexed element in tuple using merge sort.

    >>> names = [('АГНІЯ', 2), ('АДЕЛІНА', 20), ('АГІЯ', 1), ('АДЕЛІЯ', 5)]
    >>> merge_sort_names(names, 1)
    [('АГІЯ', 1), ('АГНІЯ', 2), ('АДЕЛІЯ', 5), ('АДЕЛІНА', 20)]
    >>> names = [('АБДУЛ', 100), ('ЯРИНА', 5), ('ВОЛОДИМИР', 3)]
    >>> merge_sort_names(names, 0)
    [('АБДУЛ', 100), ('ВОЛОДИМИР', 3), ('ЯРИНА', 5)]
    '''
    if len(names) <= 1:
        return names.copy()

    mid = len(names) // 2
    left = merge_sort_names(names[:mid], key)
    right = merge_sort_names(names[mid:], key)

    merge_sorted = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][key] <= right[j][key]:
            merge_sorted.append(left[i])
            i += 1
        else:
            merge_sorted.append(right[j])
            j += 1

    merge_sorted.extend(left[i:])
    merge_sorted.extend(right[j:])

    return merge_sorted


def binary_search_names_bounded_by_count(names, n):
    '''
    Searches for the last index of names in a sorted list of tuples
    with number less than or equal to n using binary search.

    >>> names = [('АГНІЯ', 1), ('АДЕЛІНА', 1), ('АНТОНІНА', 2), ('АНЖЕЛА', 3), ('АННА', 5)]
    >>> binary_search_names_bounded_by_count(names, 1)
    1
    >>> binary_search_names_bounded_by_count(names, 3)
    3
    '''
    l, r = 0, len(names) - 1
    while l <= r:
        mid = (l + r) // 2
        if names[mid][1] > n:
            r = mid - 1
        elif mid == len(names) - 1 or names[mid + 1][1] > n:
            return mid
        else:
            l = mid + 1
    return -1


def find_names(file_path):
    '''
    Returns a tuple with:
    1) set of the 3 most popular names;
    2) tuple (count, set) of names that occur only once;
    3) tuple (letter, names count, children count) for the letter
        that starts the most different names.'''

    names_sorted = merge_sort_names(get_names(file_path), 1)

    # множина з трьох найпопулярніших імен
    popular_names = set(name for name, num in names_sorted[-3:])

    # кортеж:
    #   1) кількість імен, що трапляються лише раз
    #   2) множина цих імен

    last_idx = binary_search_names_bounded_by_count(names_sorted, 1)
    one_time = (last_idx + 1, {name for name, n in names_sorted[: last_idx + 1]})

    # one_time_names = set()
    # for name, num in names_sorted:
    #     if num > 1:
    #         break
    #     one_time_names.add(name)
    # one_time = (len(one_time_names), one_time_names)

    # кортеж:
    #   1) літера, з якої починаються найбільше різних імен
    #   2) кількість таких імен
    #   3) кількість дітей з цими іменами
    names_sorted = merge_sort_names(names_sorted, key=0)

    max_letter_info = ('', 0, 0)
    curr_letter = names_sorted[0][0][0]
    curr_names = []
    for name, n in names_sorted:
        if name[0] != curr_letter:
            if max_letter_info[1] < len(curr_names):
                children_count = sum(num for _, num in curr_names)
                max_letter_info = (curr_letter, len(curr_names), children_count)
            curr_letter = name[0]
            curr_names = []
        curr_names.append((name, n))
    if max_letter_info[1] < len(curr_names):
        children_count = sum(num for _, num in curr_names)
        max_letter_info = (curr_letter, len(curr_names), children_count)

    return (popular_names, one_time, max_letter_info)


if __name__ == '__main__':
    import doctest

    print(doctest.testmod())

    # print(find_names('girl_names.txt'))
