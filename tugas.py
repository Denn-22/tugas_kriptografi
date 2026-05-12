import hashlib

def buat_hash_md5(nama, email, nomor_hp):
    """Membuat hash MD5 dari data profil user"""
    data_gabung = f"{nama}{email}{nomor_hp}"
    hash_md5 = hashlib.md5(data_gabung.encode()).hexdigest()
    return hash_md5

def input_data_user(label="awal"):
    """Menerima input data user"""
    print(f"\n{'='*40}")
    print(f"  Input Data Profil User ({label.upper()})")
    print(f"{'='*40}")
    nama     = input("  Nama     : ")
    email    = input("  Email    : ")
    nomor_hp = input("  Nomor HP : ")
    return nama, email, nomor_hp

def tampilkan_profil(nama, email, nomor_hp, hash_md5, label=""):
    print(f"\n--- Data Profil {label} ---")
    print(f"  Nama     : {nama}")
    print(f"  Email    : {email}")
    print(f"  Nomor HP : {nomor_hp}")
    print(f"  Hash MD5 : {hash_md5}")

def main():
    print("\n" + "="*40)
    print("  CEK PERUBAHAN DATA PROFIL USER (MD5)")
    print("="*40)

    # Step 1: Input data awal
    nama1, email1, hp1 = input_data_user("awal")
    hash_awal = buat_hash_md5(nama1, email1, hp1)
    tampilkan_profil(nama1, email1, hp1, hash_awal, "AWAL")

    print("\n" + "-"*40)
    print("  Hash awal disimpan.")
    print("-"*40)

    # Step 2: Input data baru
    nama2, email2, hp2 = input_data_user("baru")
    hash_baru = buat_hash_md5(nama2, email2, hp2)
    tampilkan_profil(nama2, email2, hp2, hash_baru, "BARU")

    # Step 3: Bandingkan hash
    print(f"\n{'='*40}")
    print("  PERBANDINGAN HASH MD5")
    print(f"{'='*40}")
    print(f"  Hash Lama : {hash_awal}")
    print(f"  Hash Baru : {hash_baru}")
    print(f"{'='*40}")

    # Step 4: Status perubahan
    if hash_awal == hash_baru:
        print("  STATUS    : ✅ Data TIDAK berubah")
        print("  (Hash MD5 sama — data profil identik)")
    else:
        print("  STATUS    : ⚠️  Data TELAH BERUBAH / DIMODIFIKASI")
        print("  (Hash MD5 berbeda — data profil telah diubah)")
    print("="*40 + "\n")

if __name__ == "__main__":
    main()