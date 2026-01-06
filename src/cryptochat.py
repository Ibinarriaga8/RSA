"""
cryptochat.py

Discrete Mathematics - IMAT
ICAI, Universidad Pontificia Comillas
Group: GP02B

Members:
    - Jorge Ibinarriaga Robles
    - Miguel Angel Huamani Salinas

Description:
A command-line interface for encrypted communication between two users
using the RSA Vault library.
"""

import sys
from src.rsa import RSA


class User:
    """
    Represents a chat participant with an associated RSA instance
    loaded from their stored key files.
    """

    def __init__(self, name: str, n: int, e: int, padding: int, d: int):
        self.name = name
        # Initialize the RSA class with existing parameters
        self.rsa = RSA(padding_digits=padding)
        self.rsa.n = n
        self.rsa.e = e
        self.rsa.d = d


def load_user(username: str) -> User:
    """
    Loads public and private keys from the 'Users' directory
    to create a User instance.
    """
    
    try:
        # Load Public Key Data
        with open(f"Users/pub_{username}.txt", "r") as f:
            n = int(f.readline().strip())
            e = int(f.readline().strip())
            padding = int(f.readline().strip())

        # Load Private Key Data
        with open(f"Users/priv_{username}.txt", "r") as f:
            d = int(f.readline().strip())

        return User(username, n, e, padding, d)

    except FileNotFoundError:
        raise FileNotFoundError(f"User '{username}' keys not found in 'Users/' directory.")
    except ValueError:
        raise ValueError(f"Key files for '{username}' are corrupted or improperly formatted.")


def main():
    """
    Main chat loop for encrypting and decrypting messages.
    """
    
    args = sys.argv
    if len(args) != 3:
        print("Usage: python cryptochat.py <your_username> <recipient_username>")
        return

    my_name, target_name = args[1], args[2]

    try:
        # Current user needs their private key (to decrypt)
        me = load_user(my_name)
        # Recipient's public key is needed (to encrypt for them)
        recipient = load_user(target_name)
    except (FileNotFoundError, ValueError) as error:
        print(f"Initialization Error: {error}")
        return

    print(f"\n--- RSA CryptoChat: {me.name} -> {recipient.name} ---")
    
    while True:
        print("\n[C] Enrypt | [D] Decrypt | [S] System Exit")
        choice = input("Select an option: ").upper()

        if choice == "S":
            print("Exiting CryptoChat...")
            break

        elif choice == "C":
            # Encrypting for the recipient using their public key
            message = input("Enter plain text to encrypt: ")
            cipher_list = recipient.rsa.encrypt_string(message, recipient.rsa.n, recipient.rsa.e)
            
            print("\nEncrypted Message (Send this to recipient):")
            print(" ".join(map(str, cipher_list)))

        elif choice == "D":
            # Decrypting for myself using my private key
            try:
                raw_input = input("Enter encrypted message (numbers separated by space): ")
                cipher_list = [int(num) for num in raw_input.strip().split(" ")]
                
                decrypted_message = me.rsa.decrypt_string(cipher_list)
                print(f"\nDecrypted Message: {decrypted_message}")
            except (ValueError, ZeroDivisionError):
                print("\nError: Could not decrypt. Ensure the message is correct and for you.")

        else:
            print("Invalid option. Please choose C, D, or S.")


if __name__ == "__main__":
    main()