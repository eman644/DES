import os
import random
from Crypto.Cipher import DES, AES
import matplotlib.pyplot as plt

# ----------------- Helper Functions -----------------
def flip_bit(data: bytes, bit_index: int) -> bytes:
    """Flip one bit at the specified bit_index in a bytes object."""
    byte_index = bit_index // 8
    bit_position = bit_index % 8
    flipped_byte = data[byte_index] ^ (1 << (7 - bit_position))
    return data[:byte_index] + bytes([flipped_byte]) + data[byte_index + 1:]

def count_bit_diff(a: bytes, b: bytes) -> int:
    """Count number of differing bits between two byte strings."""
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))

# ----------------- Avalanche Test Function -----------------
def avalanche_test(cipher_name, cipher_class, block_size_bytes, key_size_bytes):
    trials = 1000
    key = os.urandom(key_size_bytes)
    bit_changes_plaintext = []
    bit_changes_key = []

    # Avalanche due to plaintext bit flip
    for _ in range(trials):
        plaintext1 = os.urandom(block_size_bytes)
        bit_to_flip = random.randint(0, block_size_bytes * 8 - 1)
        plaintext2 = flip_bit(plaintext1, bit_to_flip)

        cipher = cipher_class.new(key, cipher_class.MODE_ECB)
        c1 = cipher.encrypt(plaintext1)
        c2 = cipher.encrypt(plaintext2)

        bit_changes_plaintext.append(count_bit_diff(c1, c2))

    # Avalanche due to key bit flip
    plaintext = os.urandom(block_size_bytes)
    for _ in range(trials):
        key1 = os.urandom(key_size_bytes)
        bit_to_flip = random.randint(0, key_size_bytes * 8 - 1)
        key2 = flip_bit(key1, bit_to_flip)

        cipher1 = cipher_class.new(key1, cipher_class.MODE_ECB)
        cipher2 = cipher_class.new(key2, cipher_class.MODE_ECB)

        c1 = cipher1.encrypt(plaintext)
        c2 = cipher2.encrypt(plaintext)

        bit_changes_key.append(count_bit_diff(c1, c2))

    avg_plaintext = sum(bit_changes_plaintext) / trials
    avg_key = sum(bit_changes_key) / trials

    print(f"\n=== {cipher_name} Results ===")
    print(f"Average bit change (Plaintext flip): {avg_plaintext:.2f} / {block_size_bytes * 8}")
    print(f"Average bit change (Key flip):       {avg_key:.2f} / {block_size_bytes * 8}")

    return bit_changes_plaintext, bit_changes_key


# ----------------- Run for DES and AES -----------------
des_plain, des_key = avalanche_test("DES", DES, 8, 8)
aes_plain, aes_key = avalanche_test("AES", AES, 16, 16)

# ----------------- Plot Results -----------------
plt.figure(figsize=(10, 6))
plt.plot(range(1, 1001), des_plain, label='DES - Plaintext Bit Flip', color='blue', alpha=0.6)
plt.plot(range(1, 1001), aes_plain, label='AES - Plaintext Bit Flip', color='green', alpha=0.6)
plt.axhline(32, color='blue', linestyle='--', label='DES Expected ≈ 32 bits')
plt.axhline(64, color='green', linestyle='--', label='AES Expected ≈ 64 bits')
plt.title('Avalanche Effect Comparison: DES vs AES (Plaintext Bit Flip)')
plt.xlabel('Trial Number')
plt.ylabel('Bits Changed in Ciphertext')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# --- Optional: separate graph for key flips ---
plt.figure(figsize=(10, 6))
plt.plot(range(1, 1001), des_key, label='DES - Key Bit Flip', color='red', alpha=0.6)
plt.plot(range(1, 1001), aes_key, label='AES - Key Bit Flip', color='orange', alpha=0.6)
plt.axhline(32, color='red', linestyle='--', label='DES Expected ≈ 32 bits')
plt.axhline(64, color='orange', linestyle='--', label='AES Expected ≈ 64 bits')
plt.title('Avalanche Effect Comparison: DES vs AES (Key Bit Flip)')
plt.xlabel('Trial Number')
plt.ylabel('Bits Changed in Ciphertext')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
