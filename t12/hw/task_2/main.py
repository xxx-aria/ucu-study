'''Smarties and high iq.'''


def read_file(file_path: str) -> dict[str, int]:
    '''
    Reads people from the file.

    >>> import tempfile, os
    >>> content = '#data from https://iqcertificate.org/famous-people-iq-score\\n\
Mark Zuckerberg,152\\nWill Smith,157'
    >>> with tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8') as tmp:
    ...     _ = tmp.write(content)
    >>> read_file(tmp.name)
    {'Mark Zuckerberg': 152, 'Will Smith': 157}
    '''
    smarties = {}
    with open(file_path, mode='r', encoding='utf-8') as f:
        f.readline()
        for line in f:
            name, iq = line.strip().split(',')
            smarties[name] = int(iq)
    return smarties


def quick_sort_smarties(people: dict[str, int]) -> dict[str, int]:
    '''
    Sorts smarties by iq (in descending order)
    and name (in lexicographical order) using quick sort.

    >>> smarties = {'Quentin Tarantino': 163, 'Emma Watson': 132,\
'Bill Gates': 160, 'Marilyn vos Savant': 186, "Conan O'Brien": 160}
    >>> quick_sort_smarties(smarties)
    {'Marilyn vos Savant': 186, 'Quentin Tarantino': 163, \
'Bill Gates': 160, "Conan O'Brien": 160, 'Emma Watson': 132}
    '''
    people = people.copy()
    if len(people) <= 1:
        return people
    pivot_p = list(people)[len(people) // 2]
    pivot_iq = people[pivot_p]

    left = {}
    right = {}
    for p, iq in people.items():
        if iq > pivot_iq:
            left[p] = iq
        elif iq < pivot_iq:
            right[p] = iq
        else:
            if p < pivot_p:
                left[p] = iq
            elif p > pivot_p:
                right[p] = iq
    return quick_sort_smarties(left) | {pivot_p: pivot_iq} | quick_sort_smarties(right)


def find_smartest_smartie(smarties: dict[str, int], limit_iq: int) -> tuple[str, int]:
    '''
    Linearly finds person with the highest iq.
    If few people with the same iq exist, first one is returned.

    >>> smarties = {'Quentin Tarantino': 163, 'Emma Watson': 132,\
    'Bill Gates': 160, 'Marilyn vos Savant': 186, "Conan O'Brien": 160}
    >>> find_smartest_smartie(smarties, 170)
    ('Quentin Tarantino', 163)
    '''
    max_iq = ('', 0)
    for smartie, iq in smarties.items():
        if iq > limit_iq:
            continue
        if iq > max_iq[1]:
            max_iq = (smartie, iq)
    return max_iq


def rescue_people(smarties, limit_iq) -> tuple[int, list[list[str]]]:
    '''
    Picks people to rescue in order.

    >>> smarties = {"Steve Jobs": 160, "Albert Einstein": 160, \
"Sir Isaac Newton": 195, "Nikola Tesla": 189}
    >>> rescue_people(smarties, 500)
    (2, [['Sir Isaac Newton', 'Nikola Tesla'], ['Albert Einstein', 'Steve Jobs']])
    '''
    rescues_n = 0
    rescued = []
    not_taken = quick_sort_smarties(smarties)

    while not_taken:
        curr_take = []
        space_left = limit_iq
        while space_left >= 130:
            name, iq = find_smartest_smartie(not_taken, space_left)
            if not name:
                break
            curr_take.append(name)
            not_taken.pop(name)
            space_left -= iq
        rescues_n += 1
        rescued.append(curr_take)

    return (rescues_n, rescued)


if __name__ == '__main__':
    import doctest

    print(doctest.testmod())

    # print(read_file('smart_people.txt'))
