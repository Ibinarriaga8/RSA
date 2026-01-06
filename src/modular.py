"""
modular.py

Discrete Mathematics - IMAT
ICAI, Universidad Pontificia Comillas

Group: GP02B
Members:
    - Jorge Ibinarriaga Robles
    - Miguel Angel Huamani Salinas

Description:
Library for performing calculations and solving problems in modular arithmetic.
"""

from typing import Tuple, List, Dict
import random
import math
from src.errors import IncompatibleEquationError, NoSolutionError

def is_prime(n: int) -> bool:
    """ 
    Receives an integer n and returns True if it is a prime number and False otherwise.

    Args:
        n (int): Integer
    
    Returns:
        bool: True if the integer is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    else:
        # Implementation of the Miller-Rabin Primality Test
        iterations = 5
        
        s, d = 0, n - 1
        while d % 2 == 0:
            s += 1
            d //= 2

        for _ in range(iterations):
            a = random.randint(2, n - 2)
            x = pow(a, d, n)
            
            if x == 1 or x == n - 1:
                continue

            for _ in range(s - 1):
                x = pow(x, 2, n)
                if x == n - 1:
                    break
            else:
                # Deterministic check for smaller numbers
                for a in range(2, min(n - 2, int(2 * math.log(n)**2))):
                    if power_mod_p(a, n - 1, n) != 1:
                        return False
                return False

        return True

def get_prime_list(start: int, end: int) -> list:
    """ 
    Returns a list of prime numbers in the interval [start, end).
    """ 
    if (start < 0 and end < 0) or (end <= start):
        return []
    elif start < 0 and end > 0:
        return get_prime_list(2, end)
    else:
        primes_mask = [True for i in range(end + 1)]
        p = 2
        while p * p <= end:
            if primes_mask[p] == True:
                for i in range(p * 2, end + 1, p):
                    primes_mask[i] = False
            p += 1
        
        primes_mask[0] = primes_mask[1] = False
        
        return [p for p in range(start, end) if primes_mask[p]]

def factorize(n: int) -> dict:
    """
    Decomposes an integer into its prime factors.
    """
    if n > 1:
        factors = dict()
        return factorize_recursive(n, factors)
    elif n == 1:
        return {1: 1}
    elif n == 0:
        return {}
    else:
        res = {-1: 1}
        res.update(factorize(abs(n)))
        return res

def factor_brute_force(n: int) -> int:
    """ Returns a prime factor using trial division. """
    possible_factors = get_prime_list(1, int(math.sqrt(n)) + 1)
    for factor in possible_factors:
        if n % factor == 0:
            return factor
    return n

def pollard_rho(n: int) -> int:
    """ Pollard's rho algorithm to find a non-trivial factor. """
    g = lambda x: (x*x + 1) % n
    tortoise = 2
    hare = 2
    divisor = 1
    while divisor == 1:
        tortoise = g(tortoise)
        hare = g(g(hare))
        divisor = gcd(abs(tortoise - hare), n)
    
    if divisor == n:
        return factor_brute_force(n)
    else:
        return divisor
    
def factorize_recursive(n: int, factors: dict) -> dict:
    """ Recursive helper for the factorization process. """
    if is_prime(n):
        factors[n] = factors.get(n, 0) + 1
    else:
        p = pollard_rho(n)
        q = n // p
        factorize_recursive(p, factors)
        factorize_recursive(q, factors)
    return factors

def gcd(a: int, b: int) -> int:
    """ Calculates the greatest common divisor. """
    a, b = abs(a), abs(b)
    while a != 0:
        a, b = b % a, a
    return b

def bezout(a: int, b: int) -> tuple:
    """ Extended Euclidean Algorithm. Returns (gcd, x, y). """
    if b == 0:
        return (a, 1, 0)
    if a == 0:
        return (b, 0, 1)
    else:
        g, x0, y0 = bezout(b, a % b)
        x = y0
        y = x0 - (a // b) * y0
        return (g, x, y)

def are_coprime(n: int, m: int) -> bool:
    """ Checks if two numbers are coprime. """
    return gcd(n, m) == 1

def power_mod_p(base: int, exp: int, p: int) -> int:
    """ Calculates (base^exp) % p. """
    if p == 0:
        raise ZeroDivisionError("Modulus cannot be 0")
    
    p = abs(p)
    result = 1
    base = base % p

    if exp == -1:
        result = inverse_mod_p(base, p)
    elif exp < 0:
        result = 0 
    else:
        while exp > 0:
            if exp % 2 == 1:
                result = (result * base) % p
            base = (base * base) % p
            exp = exp // 2
    return result

def inverse_mod_p(n: int, p: int) -> int:
    """ Calculates modular multiplicative inverse. """
    if p == 0:
        raise ZeroDivisionError("Modulus cannot be 0")

    g, x, y = bezout(n, p)
    if g != 1:
        raise ZeroDivisionError(f"Number {n} is not invertible modulo {p}")
    
    return x % p

def euler_phi(n: int) -> int:
    """ Calculates Euler's Totient function. """
    if n == 1:
        return 1
    elif is_prime(n):
        return n - 1
    else:
        result = 1
        factors = factorize(n) 
        for p, k in factors.items():
            result *= (p - 1) * p**(k - 1)
        return result

def legendre_symbol(n: int, p: int) -> int:
    """ Calculates the Legendre symbol (n/p). """
    if p == 0:
        raise ZeroDivisionError("Modulus cannot be 0")
    if n % p == 0:
        return 0
    if power_mod_p(n, (p - 1) // 2, p) == 1:
        return 1
    else:
        return -1

def solve_congruence_system(a_list: List[int], b_list: List[int], p_list: List[int]) -> Tuple[int, int]:
    """ 
    Solves a system of congruences x ≡ b_i (mod p_i).
    """
    total_modulus = 1
    for p in p_list:
        total_modulus *= p

    solution = 0
    for k in range(len(a_list)):
        n_k = total_modulus // p_list[k]
        x_k = inverse_mod_p(n_k, p_list[k])

        if x_k is None:
            raise IncompatibleEquationError("System cannot be solved")

        solution += b_list[k] * n_k * x_k

    return solution % total_modulus, total_modulus