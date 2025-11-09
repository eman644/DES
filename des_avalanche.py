import os
import random
from Crypto.Cipher import DES
import matplotlib.pyplot as plt

# --- Helper Functions ---

def flip_bit(data: bytes, bit_index: int) -> bytes:
    """Flip one bit at the specified bit_index in the 64-bit block."""
    byte_index = bit_index // 8
    bit_position = bit_index % 8
    flipped_byte = data[byte_index] ^ (1 << (7 - bit_position))
    return data[:byte_index] + bytes([flipped_byte]) + data[byte_index + 1:]

def count_bit_diff(a: bytes, b: bytes) -> int:
    """Count how many bits differ between two 8-byte (64-bit) values."""
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))

# --- Experiment Parameters ---
trials = 1000
key = os.urandom(8)  # Fixed 64-bit DES key

bit_changes_plaintext = []
bit_changes_key = []

# --- Part 1: Avalanche due to plaintext bit flip ---
for _ in range(trials):
    plaintext1 = os.urandom(8)
    bit_to_flip = random.randint(0, 63)
    plaintext2 = flip_bit(plaintext1, bit_to_flip)

    cipher = DES.new(key, DES.MODE_ECB)
    c1 = cipher.encrypt(plaintext1)
    c2 = cipher.encrypt(plaintext2)

    bit_changes_plaintext.append(count_bit_diff(c1, c2))

# --- Part 2: Avalanche due to key bit flip ---
plaintext = os.urandom(8)  # Fixed plaintext
for _ in range(trials):
    key1 = os.urandom(8)
    bit_to_flip = random.randint(0, 63)
    key2 = flip_bit(key1, bit_to_flip)

    cipher1 = DES.new(key1, DES.MODE_ECB)
    cipher2 = DES.new(key2, DES.MODE_ECB)

    c1 = cipher1.encrypt(plaintext)
    c2 = cipher2.encrypt(plaintext)

    bit_changes_key.append(count_bit_diff(c1, c2))

# --- Results ---
avg_plaintext = sum(bit_changes_plaintext) / trials
avg_key = sum(bit_changes_key) / trials

print(f"Average bit change (plaintext difference): {avg_plaintext:.2f}")
print(f"Average bit change (key difference): {avg_key:.2f}")

# --- Plot ---
plt.figure(figsize=(10, 6))
plt.plot(range(1, trials + 1), bit_changes_plaintext, label='Plaintext Bit Change', alpha=0.7)
plt.plot(range(1, trials + 1), bit_changes_key, label='Key Bit Change', alpha=0.7, color='red')
plt.axhline(32, color='gray', linestyle='--', label='Expected ≈ 32 bits')
plt.title('Avalanche Effect in DES Encryption')
plt.xlabel('Trial Number')
plt.ylabel('Number of Bits Changed in Ciphertext (out of 64)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
