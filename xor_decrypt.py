# Get the XOR key from the user and convert it to an integer
k = int(input("Enter XOR key: "), 0)

# Validate that the key is a single byte (0 to 255)
if 0 <= k <= 255:
    # Read the hex ciphertext and strip any spaces
    s = input("Enter ciphertext (HEX): ").strip().replace(" ", "")
    # Convert the hex string into raw bytes
    b = bytes.fromhex(s)
    res = []
    # XOR each byte with the key
    for x in b:
        res.append(x ^ k)
    # Decode the decrypted bytes back into readable text and display it
    ans = bytes(res).decode("utf-8", errors="replace")
    print("Decrypted message:", ans)
else:
    print("Error: Key must be between 0 and 255.")
