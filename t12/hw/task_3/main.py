'''Arrakis'''


def check_ticket(ticket: str) -> bool:
    '''Checks ticket length and the content.

    >>> check_ticket("ГГХГХХГЛЛП")
    True
    >>> check_ticket("ГГХГХХЛЛГП")
    False
    >>> check_ticket("Вагон 7, місце 3")
    False
    >>> check_ticket("ГГХГХХГЛЛ")
    False
    >>> check_ticket(123)
    False
    '''
    if not isinstance(ticket, str):
        return False
    if len(ticket) != 10:
        return False
    for symb in ticket[:7]:
        if symb not in ('Г', 'Х'):
            return False
    for symb in ticket[7:]:
        if symb not in ('П', 'Л'):
            return False
    return True


def transform_ticket(ticket: str) -> tuple[int, int, int] | None:
    '''
    Transforms ticket into an understandable version.

    >>> transform_ticket("ГГХГХХГЛЛП")
    (3, 7, 2)
    >>> transform_ticket("ГГХГХХЛЛГП")
    >>> transform_ticket("Вагон 7, місце 3")
    >>> transform_ticket("ГГГГГГГЛЛЛ")
    (1, 1, 1)
    >>> transform_ticket("ХХХХХХХППП")
    (16, 8, 8)
    '''
    if not check_ticket(ticket):
        return None

    letters = iter(ticket)
    l, r = 1, 128
    for _ in range(7):
        letter = next(letters)
        diff = (r - l + 1) // 2
        if letter == 'Г':
            r -= diff
        elif letter == 'Х':
            l += diff

    if l != r:
        return None

    kupe = l

    l, r = 1, 8
    for _ in range(3):
        letter = next(letters)
        diff = (r - l + 1) // 2
        if letter == 'Л':
            r -= diff
        elif letter == 'П':
            l += diff

    if l != r:
        return None

    place = l

    return ((kupe - 1) // 8 + 1, (kupe - 1) % 8 + 1, place)


if __name__ == '__main__':
    import doctest

    print(doctest.testmod())
