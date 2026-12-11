# XOR Decryption Tool

A Python command-line utility built for the **ASTU Excellence Club Cybersecurity Bootcamp** to decrypt hexadecimal ciphertexts encrypted with a single-byte XOR key.

## How XOR Encryption Works
XOR (Exclusive OR) compares bits one by one, returning `1` if two bits are different and `0` if they are identical. Because applying the same XOR key twice cancels out (`(Plaintext ^ Key) ^ Key = Plaintext`), the exact same operation decrypts the message.

## How to Run
1. Ensure Python 3 is installed on your machine.
2. Clone or download this repository.
3. Run the script in your terminal:
   ```bash
   python xor_decrypt.py
   ```
4. Enter the single-byte XOR key (`0–255`) and the encrypted ciphertext in hexadecimal format.

## Example Usage
```text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357
Decrypted message: astuEC{xor_needs_a_key}
```
