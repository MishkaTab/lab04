def iter_quick_pow(base: int, degree: int) -> int|float:
    if degree == 0:
        return 1
    
    isNegativPow = False

    if degree < 0:
        degree = abs(degree)
        isNegativPow = True

    
    result = 1

   
    while degree // 2 > 0:
        if degree%2:
            result *= base
        degree //= 2
        base **= 2

    result *= base

    return (1/result) if isNegativPow else result


def recursive_iter_quick_pow(base: int|float, degree: int) -> int|float:

    if not isinstance(degree, int):
        raise ValueError("Нецелая степень!")
    if not (isinstance(base, int) or isinstance(base, float)):
        raise ValueError("Основание - не число!")


    if degree == 0:
        return 1
    if degree < 0:
        return 1/recursive_iter_quick_pow(base, abs(degree))
    if degree == 1:
        return base

    if degree%2:
        return base * recursive_iter_quick_pow(base, degree-1)

    return recursive_iter_quick_pow(base**2, degree//2)



# print(recurive_iter_quick_pow(2, 3.3))
