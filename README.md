# RSA Vault: Secure Messaging & Modular Arithmetic

**RSA Vault** is a professional-grade Python library designed for secure communication using the RSA encryption algorithm. Built on a robust modular arithmetic core, it provides an object-oriented interface for key generation, character encoding, and data encryption.

---

## 🚀 Features

- **Modular Arithmetic Core**: High-performance implementations of Miller–Rabin primality testing, Pollard's Rho factorization, and the Extended Euclidean Algorithm.
- **RSA Implementation**: Full lifecycle support for key generation (public/private), character-to-integer encoding, and message encryption/decryption.
- **CryptoChat CLI**: A command-line interface allowing two users to exchange encrypted messages securely.
- **Standardized Tooling**: Managed with **Poetry** for dependencies and **Ruff** for high-speed linting and formatting.

---

## 🛠 Project Structure

```text
RSA_Vault/
├── src/
│   └── rsa_vault/
│       ├── modular.py
│       ├── rsa.py
│       ├── key_manager.py
│       ├── cryptochat.py
│       └── errors.py
├── tests/
│   ├── test_modular.py
│   └── test_rsa.py
├── users/
├── pyproject.toml
└── README.md
```

---

## 📦 Installation & Setup

### Prerequisites
Python ^3.11

### Dependency Management

```bash
poetry install
source .venv/bin/activate
```

---

## 📖 Usage Guide

### Generating Keys

```bash
poetry run python src/rsa_vault/key_manager.py
```

### Running CryptoChat

```bash
poetry run python src/rsa_vault/cryptochat.py <your_username> <recipient_username>
```

---

## 🧪 Testing

```bash
poetry run pytest
poetry run pytest --cov=src/rsa_vault
```

---

## 📝 Mathematical Foundation

- Key Generation: n = p · q
- Encryption: c = m^e mod n
- Decryption: m = c^d mod n

---

## 👥 Contributors

- Jorge Ibinarriaga Robles  
- Miguel Angel Huamani Salinas  

Discrete Mathematics – IMAT  
Universidad Pontificia Comillas
