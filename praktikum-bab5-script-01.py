# ============================================
# Demo Block Cipher (AES) vs Stream Cipher (XOR)
# ============================================
print("NIM            : 231011400123")
print("Nama Lengkap   : Alexius Grenaldi Hasiolan Sihombing")
print("Dosen          : Dr. Arie Gunawan, S.Kom., MMSI.")
print("Mata Kuliah    : Kriptografi")
print("Kelas          : K-01")
print("Program Studi  : Teknik Informatika")


from Crypto.Cipher import AES
import os
# --------------------------------------------
# 1. Block Cipher: AES (128-bit block, 128-bit key)
# --------------------------------------------
def demo_block_cipher(plaintext):
 # AES membutuhkan key 16 byte (128-bit)
 key = os.urandom(16)
 cipher = AES.new(key, AES.MODE_ECB) # Mode ECB untuk demo sederhana
 # Padding plaintext agar panjang kelipatan 16
 pad_len = 16 - (len(plaintext) % 16)
 padded_plain = plaintext + chr(pad_len) * pad_len
 # Enkripsi
 ciphertext = cipher.encrypt(padded_plain.encode())

 # Dekripsi
 decrypted = cipher.decrypt(ciphertext)
 unpad_len = decrypted[-1]
 decrypted_text = decrypted[:-unpad_len].decode()
 return key.hex(), ciphertext.hex(), decrypted_text
# --------------------------------------------
# 2. Stream Cipher: XOR dengan keystream acak
# --------------------------------------------
def xor_stream_cipher(plaintext):
 # Membuat keystream sepanjang plaintext
 keystream = os.urandom(len(plaintext))

 # Enkripsi: plaintext XOR keystream
 ciphertext = bytes([ord(p) ^ k for p, k in zip(plaintext, keystream)])

 # Dekripsi: ciphertext XOR keystream
 decrypted = ''.join([chr(c ^ k) for c, k in zip(ciphertext, keystream)])

 return keystream.hex(), ciphertext.hex(), decrypted
# --------------------------------------------
# Main Demo
# --------------------------------------------
if __name__ == "__main__":
 plaintext = "Keamanan informasi bergantung pada teknik enkripsi yang kuat by Alexius"
 print("=== BLOCK CIPHER (AES-128) ===")
 key, ciphertext, decrypted = demo_block_cipher(plaintext)
 print("Key :", key)
 print("Ciphertext:", ciphertext)
 print("Decrypted :", decrypted)
 print("\n=== STREAM CIPHER (XOR sederhana) ===")
 keystream, ct, dec = xor_stream_cipher(plaintext)
 print("Keystream :", keystream)
 print("Ciphertext:", ct)
 print("Decrypted :", dec)
