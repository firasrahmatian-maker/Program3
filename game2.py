import math
import random

# Database negara dengan ciri-ciri dan koordinat (lat, lon)
negara_database = {
    "Jepang": {
        "ciri": ["Negara kepulauan di Asia Timur", "Terkenal dengan teknologi dan anime", "Ibu kotanya terletak di Pulau Honshu"],
        "lat": 36.2048,
        "lon": 138.2529
    },
    "Brasil": {
        "ciri": ["Negara terbesar di Amerika Selatan", "Terkenal dengan sepak bola dan hutan hujan", "Ibu kotanya ada di tengah-tengah negara"],
        "lat": -14.2350,
        "lon": -51.9253
    },
    "Mesir": {
        "ciri": ["Negara di Afrika dengan sungai panjang", "Terkenal dengan piramida kuno", "Mayoritas penduduk tinggal di pinggir sungai"],
        "lat": 26.8206,
        "lon": 30.8025
    },
    "Australia": {
        "ciri": ["Negara kepulauan di Samudra Pasifik", "Terkenal dengan kangguru dan koala", "Benua yang juga merupakan negara"],
        "lat": -25.2744,
        "lon": 133.7751
    },
    "Kanada": {
        "ciri": ["Negara besar di benua Amerika Utara", "Terkenal dengan salju dan danau", "Berbatasan dengan negara superpower"],
        "lat": 56.1304,
        "lon": -106.3468
    },
    "India": {
        "ciri": ["Negara populer di Asia Selatan", "Terkenal dengan Taj Mahal", "Memiliki Bollywood yang terkenal"],
        "lat": 20.5937,
        "lon": 78.9629
    },
    "Perancis": {
        "ciri": ["Negara di Eropa Barat", "Terkenal dengan menara ikonik", "Pusat fashion dan seni di dunia"],
        "lat": 46.2276,
        "lon": 2.2137
    },
    "Indonesia": {
        "ciri": ["Negara kepulauan terbesar di dunia", "Terkenal dengan keindahan alam tropis", "Memiliki banyak gunung berapi"],
        "lat": -0.7893,
        "lon": 113.9213
    }
}

def hitung_jarak_koordinat(lat1, lon1, lat2, lon2):
    """Menghitung jarak antara dua koordinat menggunakan rumus Haversine"""
    R = 6371  # Radius bumi dalam km
    
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    delta_lat = math.radians(lat2 - lat1)
    delta_lon = math.radians(lon2 - lon1)
    
    a = math.sin(delta_lat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    return R * c

def beri_petunjuk_jarak(jarak):
    """Memberikan deskripsi jauh/dekat berdasarkan jarak"""
    if jarak < 500:
        return "🔥 SANGAT DEKAT! Tebakan kamu hampir tepat!"
    elif jarak < 1500:
        return "🟠 CUKUP DEKAT! Kamu sudah di jalur yang benar."
    elif jarak < 3000:
        return "🟡 JAUH! Negara sebenarnya masih jauh dari tebakanmu."
    else:
        return "❄️ SANGAT JAUH! Negara sebenarnya berada di belahan bumi yang berbeda!"

def main():
    print("\n" + "="*60)
    print("     🌍 SELAMAT DATANG DI GAME TEBAK NEGARA! 🌍")
    print("="*60)
    print("Saya akan memberikan ciri-ciri negara.")
    print("Coba tebak negara yang dimaksud!")
    print("="*60 + "\n")
    
    skor = 0
    ronde = 1
    
    while True:
        # Pilih negara acak
        negara_benar = random.choice(list(negara_database.keys()))
        data_negara = negara_database[negara_benar]
        
        print(f"\n{'='*60}")
        print(f"RONDE {ronde}")
        print(f"{'='*60}")
        print("\n🔍 Ciri-ciri negara:")
        for i, ciri in enumerate(data_negara["ciri"], 1):
            print(f"   {i}. {ciri}")
        
        # Loop tebakan
        tebakan_benar = False
        percobaan = 0
        
        while not tebakan_benar:
            tebakan = input("\n📍 Tebakan negara kamu: ").strip().title()
            percobaan += 1
            
            # Cek apakah tebakan ada di database
            if tebakan not in negara_database:
                print("⚠️  Negara tidak ditemukan! Coba tebakan lain.")
                continue
            
            # Jika tebakan benar
            if tebakan == negara_benar:
                print(f"\n✅ BENAR! Negara yang dimaksud adalah {negara_benar}!")
                print(f"🎉 SELAMAT! Kamu berhasil menebak dengan {percobaan} percobaan!")
                skor += 1
                tebakan_benar = True
            else:
                # Hitung jarak antara tebakan dan jawaban benar
                data_tebakan = negara_database[tebakan]
                jarak = hitung_jarak_koordinat(
                    data_tebakan["lat"], data_tebakan["lon"],
                    data_negara["lat"], data_negara["lon"]
                )
                
                petunjuk = beri_petunjuk_jarak(jarak)
                print(f"\n❌ Tebakan salah! Negara kamu adalah {tebakan}")
                print(f"💬 {petunjuk}")
                print(f"📏 Jarak: {jarak:.0f} km dari negara sebenarnya")
        
        # Tanya lanjut atau tidak
        ronde += 1
        print(f"\n📊 Skor: {skor} negara berhasil ditebak")
        lanjut = input("\nMainkan game berikutnya? (ya/tidak): ").strip().lower()
        
        if lanjut != "ya":
            print("\n" + "="*60)
            print(f"🏆 GAME SELESAI! Total Skor: {skor}")
            print("="*60)
            print("Terima kasih telah bermain! Sampai jumpa! 👋\n")
            break

if __name__ == "__main__":
    main()
