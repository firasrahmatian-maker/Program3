secret_number = 999
attempts = 0

print("=" * 40)
print("  SELAMAT DATANG DI GAME TEBAK ANGKA!  ")
print("=" * 40)
print("Angka rahasia antara 0 sampai 1000")
print("Coba tebak angka rahasia saya!\n")

while True:
    try:
        guess_number = int(input("Masukkan tebakan kamu: "))
        attempts += 1
        
        if guess_number == secret_number:
            print("\n" + "=" * 40)
            print("🎉 SELAMAT! TEBAKAN KAMU BENAR! 🎉")
            print("=" * 40)
            print(f"Angka rahasia: {secret_number}")
            print(f"Jumlah percobaan: {attempts}")
            break
        elif guess_number < secret_number:
            print("❌ Tebakan kamu TERLALU RENDAH! Coba lagi.")
        else:
            print("❌ Tebakan kamu TERLALU TINGGI! Coba lagi.")
            
    except ValueError:
        print("⚠️  Input tidak valid! Masukkan angka yang benar.")