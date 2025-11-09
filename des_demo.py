from Crypto.Cipher import DES
from binascii import unhexlify, hexlify

# Given values
plaintext = b'12345678'
key = unhexlify('133457799BBCDFF1')

# Create DES cipher object in ECB mode
cipher = DES.new(key, DES.MODE_ECB)

# Encrypt
ciphertext = cipher.encrypt(plaintext)
print("Plaintext:", plaintext.decode())
print("Key:", key.hex().upper())
print("Ciphertext (Hex):", hexlify(ciphertext).upper().decode())

# Decrypt
decrypted_text = cipher.decrypt(ciphertext)
print("Decrypted:", decrypted_text.decode())
