"""Day 1: prime check.

Check whether an integer is prime using trial division up to sqrt(n).
Run: python3 day-01/is_prime.py
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def main() -> None:
    for n in (1, 2, 3, 4, 17, 18, 97, 100):
        print(f"{n}: {is_prime(n)}")


if __name__ == "__main__":
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(4) is False
    assert is_prime(18) is False
    assert is_prime(100) is False
    main()
