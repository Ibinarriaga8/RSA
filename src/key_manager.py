"""
key_manager.py

Discrete Mathematics - IMAT
ICAI, Universidad Pontificia Comillas
Group: GP02B

Members:
    - Jorge Ibinarriaga Robles
    - Miguel Angel Huamani Salinas

Description:
Script to register a new user by generating RSA keys and organizing them into a 'Users' folder.
"""


import os
import shutil
from src.rsa import RSA


def move_to_users_folder(filename: str, folder_name: str = "Users"):
    """
    Moves a specified file to the 'Users' directory. 
    
    If the file already exists in the destination, it prevents overwriting.
    """
    
    destination_path = os.path.join(folder_name, filename)

    if not os.path.exists(destination_path):
        shutil.move(filename, folder_name)
    else:
        print(f"Note: {filename} already exists in {folder_name}. Manual cleanup may be required.")


def main():
    """
    Main execution flow:
    1. Collects user parameters.
    2. Generates keys using the RSA class.
    3. Saves keys to temporary local files.
    4. Moves files to the organized 'Users' folder.
    """
    
    name = input("Enter a name: ")
    min_prime = int(input("Enter the minimum prime value for RSA: "))
    max_prime = int(input("Enter the maximum prime value for RSA: "))
    padding_digits = int(input("Enter the number of padding digits: "))

    # Generate keys using the refactored RSA class
    rsa_instance = RSA(min_prime, max_prime, padding_digits)

    public_file = f"pub_{name}.txt"
    private_file = f"priv_{name}.txt"

    # Write Public Key file
    with open(public_file, "w") as f:
        f.write(f"{rsa_instance.n}\n")
        f.write(f"{rsa_instance.e}\n")
        f.write(f"{rsa_instance.padding_digits}\n")

    # Write Private Key file
    with open(private_file, "w") as f:
        f.write(f"{rsa_instance.d}\n")

    # Ensure the Users directory exists
    try:
        os.mkdir("Users")
    except FileExistsError:
        print("The 'Users' folder already exists.")

    # Organize files
    move_to_users_folder(public_file)
    move_to_users_folder(private_file)
    
    print(f"Keys for '{name}' have been successfully saved to the 'Users' folder.")


if __name__ == "__main__":
    main()