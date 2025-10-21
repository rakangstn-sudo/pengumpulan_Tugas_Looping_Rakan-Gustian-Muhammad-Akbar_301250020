baris = 5 

for i in range (baris,0,-1):
    print ("*"*i)
# ========================================
# PROGRAM 1: POLA PIRAMIDA TERBALIK
# ========================================

print("=" * 40)
print("PROGRAM POLA PIRAMIDA TERBALIK")
print("=" * 40)

# Jumlah baris piramida
n = 5

# Membuat pola piramida terbalik
for i in range(n, 0, -1):
    print("*" * i)

print()

# ========================================
# PROGRAM 2: SIMULASI LOGIN
# ========================================

print("=" * 40)
print("SIMULASI LOGIN SISTEM")
print("=" * 40)

# Data login yang benar
username_benar = "admin"
password_benar = "python"

# Maksimal percobaan
max_percobaan = 3
percobaan = 0

# Loop login
while percobaan < max_percobaan:
    print(f"\nPercobaan ke-{percobaan + 1} dari {max_percobaan}")
    
    # Input username dan password
    username = input("Username: ")
    password = input("Password: ")
    
    # Cek kebenaran login
    if username == username_benar and password == password_benar:
        print("\n" + "=" * 40)
        print("LOGIN BERHASIL!")
        print(f"Selamat datang, {username}!")
        print("=" * 40)
        break
    else:
        percobaan += 1
        sisa = max_percobaan - percobaan
        
        if sisa > 0:
            print(f"❌ Login gagal! Username atau password salah.")
            print(f"Sisa percobaan: {sisa}")
        else:
            print("\n" + "=" * 40)
            print("❌ LOGIN GAGAL!")
            print("Anda telah mencapai batas maksimal percobaan.")
            print("Akun dikunci!")
            print("=" * 40)