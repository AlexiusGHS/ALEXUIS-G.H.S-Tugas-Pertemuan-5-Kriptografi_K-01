# ==================================================
# Demo Kriptografi: DES, Triple DES, dan AES
# Library: pycryptodome
# ==================================================
print("NIM            : 231011400123")
print("Nama Lengkap   : Alexius Grenaldi Hasiolan Sihombing")
print("Dosen          : Dr. Arie Gunawan, S.Kom., MMSI.")
print("Mata Kuliah    : Kriptografi")
print("Kelas          : K-01")
print("Program Studi  : Teknik Informatika")


from Crypto.Cipher import DES, DES3, AES
from Crypto.Random import get_random_bytes
import base64
# --- Fungsi bantu untuk padding (agar panjang data sesuai ukuran blok) ---
def pad(text, block_size):
 pad_len = block_size - (len(text) % block_size)
 return text + chr(pad_len) * pad_len
def unpad(text):
 pad_len = ord(text[-1])
 return text[:-pad_len]

# --- 1. DES ---
def demo_des(plaintext):
 key = get_random_bytes(8) # DES membutuhkan kunci 8 byte (56 bit efektif)
 cipher = DES.new(key, DES.MODE_ECB)
 padded_text = pad(plaintext, 8)
 ciphertext = cipher.encrypt(padded_text.encode())
 decrypted = cipher.decrypt(ciphertext).decode()
 decrypted = unpad(decrypted)
 return key.hex(), base64.b64encode(ciphertext).decode(), decrypted
# --- 2. Triple DES (3DES) ---
def demo_3des(plaintext):
 key = DES3.adjust_key_parity(get_random_bytes(16)) # 2 atau 3 kunci (16 atau 24 byte)
 cipher = DES3.new(key, DES3.MODE_ECB)
 padded_text = pad(plaintext, 8)
 ciphertext = cipher.encrypt(padded_text.encode())

 decrypted = cipher.decrypt(ciphertext).decode()
 decrypted = unpad(decrypted)
 return key.hex(), base64.b64encode(ciphertext).decode(), decrypted
# --- 3. AES ---
def demo_aes(plaintext):
 key = get_random_bytes(16) # AES-128 (16 byte)
 cipher = AES.new(key, AES.MODE_ECB)
 padded_text = pad(plaintext, 16)
 ciphertext = cipher.encrypt(padded_text.encode())
 decrypted = cipher.decrypt(ciphertext).decode()
 decrypted = unpad(decrypted)
 return key.hex(), base64.b64encode(ciphertext).decode(), decrypted

# --- MAIN DEMO ---
if __name__ == "__main__":
 plaintext = "Data sensitif memerlukan perlindungan kriptografi by ALexius"
 print("=== DEMO DES ===")
 key, ct, dec = demo_des(plaintext)
 print("Key :", key)
 print("Ciphertext:", ct)
 print("Decrypted :", dec)
 print("\n=== DEMO 3DES ===")
 key, ct, dec = demo_3des(plaintext)
 print("Key :", key)
 print("Ciphertext:", ct)
 print("Decrypted :", dec)
 print("\n=== DEMO AES (128-bit) ===")
 key, ct, dec = demo_aes(plaintext)
 print("Key :", key)
 print("Ciphertext:", ct)
 print("Decrypted :", dec)
