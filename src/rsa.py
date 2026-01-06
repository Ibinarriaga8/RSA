"""
rsa.py

Discrete Mathematics - IMAT
ICAI, Universidad Pontificia Comillas

Group: GP02B
Members:
    - Miguel Angel Huamani 
    - Jorge Ibinarriaga

Description:
Library for performing encryption and decryption using the RSA algorithm.
"""

import src.modular as mod
import random
from typing import Tuple, List
import re


class RSA:

    def __init__(self, min_prime: int = 100, max_prime: int = 1000, padding_digits: int = 0):
        """
        Initializes the RSA class and generates a key pair.
        """
        self.padding_digits = padding_digits
        self.n, self.e, self.d = self.generate_keys(min_prime, max_prime)


    @staticmethod
    def generate_prime(min_val: int, max_val: int) -> int:
        """
        Finds a random prime within the specified range using the modular library.
        """
        p = random.randint(min_val, max_val)
        while not mod.is_prime(p):
            p = random.randint(min_val, max_val)
        return p


    def generate_keys(self, min_prime: int, max_prime: int) -> Tuple[int, int, int]:
        """
        Generates RSA keys (n, e, d) using two primes between min and max.
        
        Args:
            min_prime (int): Lower bound for primes p and q.
            max_prime (int): Upper bound for primes p and q.
        """
        p = self.generate_prime(min_prime, max_prime)
        q = self.generate_prime(min_prime, max_prime)
        while p == q:
            q = self.generate_prime(min_prime, max_prime)
        
        n = p * q
        phi_n = (p - 1) * (q - 1)
        
        # Choose e such that 2 < e < phi(n) and gcd(e, phi(n)) == 1
        e = random.randint(3, phi_n - 1)
        while not mod.are_coprime(e, phi_n):
            e = random.randint(3, phi_n - 1)

        d = mod.inverse_mod_p(e, phi_n)
        return n, e, d


    def apply_padding(self, m: int) -> int:
        """
        Adds random digits to the right of the message integer.
        
        Example: 
            If m=24 and padding_digits=2, returns something like 2419.
        """
        if self.padding_digits == 0:
            return m
        
        padding = random.randint(10 ** (self.padding_digits - 1), 10 ** self.padding_digits - 1)
        return m * (10 ** self.padding_digits) + padding


    def remove_padding(self, m_padded: int) -> int:
        """
        Removes the padding digits from the end of the message.
        """
        return m_padded // (10 ** self.padding_digits)


    def encrypt(self, m: int, n: int, e: int) -> int:
        """
        Encrypts an integer message with a given public key (n, e).
        Applies padding automatically before encryption.
        """
        m_padded = self.apply_padding(m)
        return mod.power_mod_p(m_padded, e, n)


    def decrypt(self, c: int) -> int:
        """
        Decrypts a ciphertext integer using the instance's private key (d).
        Removes padding automatically after decryption.
        """
        m_padded = mod.power_mod_p(c, self.d, self.n)
        return self.remove_padding(m_padded)


    def encode_string(self, s: str) -> List[int]:
        """
        Converts a string to a list of Unicode integers.
        """
        return [ord(char) for char in s]


    def decode_string(self, m_list: List[int]) -> str:
        """
        Converts a list of Unicode integers back to a string.
        """
        try:
            return "".join(chr(n) for n in m_list)
        except ValueError:
            raise ValueError("Integer does not represent a valid Unicode character.")


    def encrypt_string(self, s: str, n: int, e: int) -> List[int]:
        """
        Encrypts a string character by character using the specified public key.
        """
        encoded = self.encode_string(s)
        return [self.encrypt(m, n, e) for m in encoded]


    def decrypt_string(self, cipher_list: List[int]) -> str:
        """
        Decrypts a list of integers back into the original string using the stored keys.
        """
        decrypted_ints = [self.decrypt(c) for c in cipher_list]
        return self.decode_string(decrypted_ints)


    @staticmethod
    def break_key(n: int, e: int) -> int:
        """
        Derives the private key d from a public key (n, e).
        This works by calculating Euler's Totient function on n.
        """
        phi_n = mod.euler_phi(n)
        return mod.inverse_mod_p(e, phi_n)


    def chosen_plaintext_attack(self, cipher_list: List[int], n: int, e: int) -> str:
        """
        Performs an attack to recover plaintext without knowing the key initially.
        Useful for unpadded messages.
        """
        d = self.break_key(n, e)
        # We assume no padding for this specific attack logic
        decrypted_ints = [mod.power_mod_p(c, d, n) for c in cipher_list]
        return self.decode_string(decrypted_ints)


def decrypt_file_x(file_path: str = "X.txt") -> str:
    """
    Helper function to read and decrypt a specific file format.
    Expects n, e in the first line and cipher blocks in the rest.
    """
    with open(file_path, "r") as f:
        # Extract public key from the first line
        public_key_line = f.readline()
        n, e = map(int, re.findall(r"\d+", public_key_line))
        
        # Extract ciphertext numbers from remaining lines
        cipher_text = []
        for line in f.readlines():
            cipher_text.extend(map(int, re.findall(r"\d+", line)))

        rsa_tool = RSA(padding_digits=0)
        return rsa_tool.chosen_plaintext_attack(cipher_text, n, e)