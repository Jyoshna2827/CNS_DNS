import pyDes

# Step 1: Take input from user
plaintext = input("Enter the plaintext message: ")
key = input("Enter 8-byte secret key: ")

# Ensure key length is 8 bytes
if len(key) != 8:
    print("Error: Key must be exactly 8 bytes long")
    exit()

# Step 2: Create DES object
des = pyDes.des(
    key,
    pyDes.ECB,
    padmode=pyDes.PAD_PKCS5
)

# Step 3: Encrypt the plaintext
ciphertext = des.encrypt(plaintext)

# Step 4: Display ciphertext
print("\nEncrypted Ciphertext:", ciphertext)

# Step 5: Decrypt the ciphertext
decrypted_text = des.decrypt(ciphertext)

# Step 6: Display decrypted text
print("Decrypted Plaintext:", decrypted_text.decode())
