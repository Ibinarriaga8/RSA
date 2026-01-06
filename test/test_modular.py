import pytest
from src.modular import (
    is_prime, get_prime_list, gcd, bezout, 
    power_mod_p, inverse_mod_p, euler_phi, solve_congruence_system,
    legendre_symbol, factorize
)
from src.errors import IncompatibleEquationError

class TestModularArithmetic:
    
    # --- Primality Tests ---
    @pytest.mark.parametrize("n, expected", [
        (2, True), (3, True), (7, True), (13, True), (18379, True),
        (1, False), (4, False), (9, False), (15, False), (-7, False), 
        (999983, True), (0, False)
    ])
    def test_is_prime(self, n, expected):
        assert is_prime(n) == expected

    def test_get_prime_list(self):
        assert get_prime_list(1, 10) == [2, 3, 5, 7]
        assert get_prime_list(10, 2) == []
        assert get_prime_list(-5, 5) == [2, 3]

    # --- Euclidean Algorithms ---
    def test_gcd(self):
        assert gcd(48, 18) == 6
        assert gcd(101, 10) == 1
        assert gcd(-48, 18) == 6

    def test_bezout(self):
        g, x, y = bezout(48, 18)
        assert g == 6
        assert 48*x + 18*y == 6

    # --- Modular Operations ---
    def test_power_mod_p(self):
        # 2^10 = 1024; 1024 % 10 = 4
        assert power_mod_p(2, 10, 10) == 4
        # Negative base: -2 % 10 = 8; 8^2 = 64; 64 % 10 = 4
        assert power_mod_p(-2, 2, 10) == 4
        
        with pytest.raises(ZeroDivisionError):
            power_mod_p(2, 2, 0)

    def test_inverse_mod_p(self):
        # 3 * 7 = 21 ≡ 1 (mod 10)
        assert inverse_mod_p(3, 10) == 7
        
        with pytest.raises(ZeroDivisionError, match="not invertible"):
            inverse_mod_p(2, 10)

    # --- Totient and Systems ---
    def test_euler_phi(self):
        # phi(10) = 4 (1, 3, 7, 9 are coprime)
        assert euler_phi(10) == 4
        # phi(13) = 12 (prime)
        assert euler_phi(13) == 12
        assert euler_phi(1) == 1

    def test_solve_congruence_system(self):
        # x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7)
        # Solution: x ≡ 23 (mod 105)
        alist = [1, 1, 1]
        blist = [2, 3, 2]
        plist = [3, 5, 7]
        r, m = solve_congruence_system(alist, blist, plist)
        assert r == 23
        assert m == 105
    @pytest.mark.parametrize("n, p, expected", [
        (2, 7, 1),   # 2 is a quadratic residue mod 7 (3^2 = 9 ≡ 2)
        (3, 7, -1),  # 3 is a quadratic non-residue mod 7
        (0, 7, 0),   # Multiple of p returns 0
        (14, 7, 0),  # Multiple of p returns 0
        (1, 11, 1),  # 1 is always a quadratic residue
        (10, 11, -1) # 10 is not a square mod 11
    ])

    def test_legendre_symbol_cases(self, n, p, expected):
        """Tests standard Legendre symbol results for various (n/p)."""
        assert legendre_symbol(n, p) == expected

    def test_legendre_symbol_zero_modulus(self):
        """Ensures a ZeroDivisionError is raised if the modulus is 0."""
        with pytest.raises(ZeroDivisionError, match="Modulus cannot be 0"):
            legendre_symbol(5, 0)


    # --- Factorization Tests ---
    @pytest.mark.parametrize("n, expected_factors", [
        (12, {2: 2, 3: 1}),      # 2^2 * 3
        (100, {2: 2, 5: 2}),     # 2^2 * 5^2
        (13, {13: 1}),           # Prime number
        (1, {1: 1}),             # Edge case defined in your code
        (0, {}),                 # Edge case defined in your code
        (-12, {-1: 1, 2: 2, 3: 1}) # Negative case handles -1 factor
    ])
    def test_factorize_output(self, n, expected_factors):
        """Verifies the prime decomposition dictionary matches expected factors."""
        assert factorize(n) == expected_factors

    def test_factorize_reconstruction(self):
        """
        Property Test: Multiplying all factors should return the original number.
        Useful for larger numbers where manual checking is difficult.
        """
        n = 123456
        factors = factorize(n)
        product = 1
        for prime, exponent in factors.items():
            product *= (prime ** exponent)
        assert product == n