# 🔐 Vigenère Cipher CLI Tool

A command-line encryption and decryption tool built with **Python** using the **Vigenère Cipher** algorithm.

This project is an educational implementation created to learn the fundamentals of **cryptography, Python, Object-Oriented Programming (OOP), input validation, exception handling, and CLI tool development**.

---

## ✨ Features

- 🔐 Encrypt text using Vigenère Cipher
- 🔓 Decrypt encrypted text
- 🔑 User-defined encryption key
- 🛡️ Input validation
- ⚠️ Exception handling with `try-except`
- 🚨 Custom errors using `raise ValueError`
- 🎨 Colored terminal output
- 📖 Built-in help menu
- 💻 Command-line interface (CLI)
- 🐍 Built with Python

---

## 🧠 What is Vigenère Cipher?

The **Vigenère Cipher** is a classical polyalphabetic substitution cipher that uses a keyword to encrypt text.

Unlike the Caesar Cipher, which uses a single fixed shift, Vigenère Cipher uses a different shift for each character based on the corresponding character in the key.

### Example

```text
Plaintext : hello
Key       : keyke
Ciphertext: rijvs
```

The encryption formula is:

```text
C = (P + K) mod 26
```

The decryption formula is:

```text
P = (C - K) mod 26
```

Where:

- `P` = plaintext character index
- `C` = ciphertext character index
- `K` = key character index
- `26` = number of letters in the alphabet

---

## ⚙️ Requirements

Before running this project, make sure you have:

- Python 3.x
- Git (optional)

Check your Python version:

```bash
python --version
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/Rasidiiii22/Vigenere-cipher.git
```

Enter the project directory:

```bash
cd Vigenere-cipher
```

Run the program:

```bash
python main.py
```

---

## 💻 Usage

When the program starts, the main menu will be displayed:

```text
[+]> choice program:

[1]> Encrypt
[2]> Decrypt
[3]> Help
[4]> Exit

[>] input choice:
```

---

### 🔐 Encrypt

Choose:

```text
1
```

Then enter the plaintext and key.

Example:

```text
[>] Input text: hello
[>] Input key: key

[>] Result: rijvs
```

---

### 🔓 Decrypt

Choose:

```text
2
```

Enter the encrypted text and the same key.

Example:

```text
[>] Input text: rijvs
[>] Input key: key

[>] Result: hello
```

---

### 📖 Help

Choose:

```text
3
```

The program displays information about:

- How the Vigenère Cipher works
- How to encrypt
- How to decrypt
- Key requirements
- Security limitations

---

### 🚪 Exit

Choose:

```text
4
```

to exit the program.

---

## 🔑 Key Validation

The encryption key must contain letters.

Valid examples:

```text
key
secret
rasidi
KEY
```

Invalid examples:

```text
key123
key!
12345
```

The program uses input validation to prevent invalid keys from being processed.

---

## 🛡️ Input Validation & Error Handling

This project uses Python's exception handling system:

```python
try:
    ...
except ValueError as error:
    ...
```

It also uses:

```python
raise ValueError(...)
```

to create custom validation errors.

Example:

```text
[>] Input key: key123

[-] Error: Key can only contain letters.
```

The program will ask the user to enter the input again instead of terminating immediately.

---

## 📂 Project Structure

```text
Vigenere-cipher/
│
├── main.py
├── README.md
└── .gitignore
```

### `main.py`

Contains:

- Vigenère Cipher encryption
- Vigenère Cipher decryption
- Input validation
- Error handling
- CLI menu
- Help menu
- Terminal color configuration

### `README.md`

Project documentation.

### `.gitignore`

Specifies files that should not be tracked by Git.

---

## 🧪 Example

### Encryption

```text
Plaintext : hello
Key       : key
Result    : rijvs
```

### Decryption

```text
Ciphertext : rijvs
Key        : key
Result     : hello
```

---

## 📚 Concepts Learned

This project helped me practice:

- Python
- Functions
- Classes and Objects
- Object-Oriented Programming (OOP)
- String manipulation
- Loops
- Conditional statements
- `enumerate()`
- String indexing
- Modular arithmetic
- Exception handling
- `try-except`
- `raise ValueError`
- Input validation
- Command-Line Interface (CLI)
- Basic cryptography
- Git
- GitHub

---

## ⚠️ Security Notice

**Vigenère Cipher is not considered secure for modern cryptographic applications.**

It is a classical cipher that can be broken using techniques such as frequency analysis and cryptanalysis.

This project is intended for:

- Educational purposes
- Learning Python
- Understanding basic cryptography
- Practicing OOP
- Learning CLI development
- Building a foundation for cybersecurity

**Do not use this implementation to protect real passwords, API keys, personal information, or other sensitive data.**

---

## 🔮 Future Improvements

Possible improvements for future versions:

- [ ] Prevent the key from advancing when encountering spaces
- [ ] Add file encryption and decryption
- [ ] Save encrypted messages to `.txt`
- [ ] Add encryption history
- [ ] Add unit tests
- [ ] Improve CLI interface
- [ ] Add stronger modern encryption algorithms
- [ ] Package the application as an executable
- [ ] Add automated testing with GitHub Actions

---

## 🎯 Learning Goal

This project is part of my journey to learn **Python, cybersecurity, networking, and cryptography**.

The main goal is to understand how classical encryption algorithms work while developing programming fundamentals and secure input-handling practices.

---

## 👨‍💻 Author

**Rasidi**

Computer Science Student

Interested in:

- 🔐 Cybersecurity
- 🐍 Python
- 🌐 Networking
- 🔒 Cryptography
- 💻 Software Development

---

## 📄 License

This project is intended for educational purposes.
