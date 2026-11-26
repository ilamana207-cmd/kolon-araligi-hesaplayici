# Sonuçları CSV dosyasına kaydetmek için csv aracını ekliyoruz.
import csv


# Kullanıcıdan sıfırdan büyük bir ölçü alıyoruz.
def pozitif_sayi_al(mesaj):
    while True:
        try:
            # Virgülle yazılmış ondalıklı sayıları noktaya çeviriyoruz.
            metin = input(mesaj).replace(",", ".")
            sayi = float(metin)

            # Ölçü pozitifse kullanmak üzere geri gönderiyoruz.
            if sayi > 0:
                return sayi

            # Sıfır veya negatif ölçü kabul etmiyoruz.
            print("Lütfen sıfırdan büyük bir sayı girin.")
        except ValueError:
            # Sayı yerine metin girilirse programın çökmesini önlüyoruz.
            print("Lütfen geçerli bir sayı girin.")


# Kullanıcıdan en az iki kolon olacak şekilde kolon sayısını alıyoruz.
def kolon_sayisi_al():
    while True:
        try:
            kolon_sayisi = int(input("Kolon sayısı (en az 2): "))

            # İki veya daha fazla kolon varsa sayıyı geri gönderiyoruz.
            if kolon_sayisi >= 2:
                return kolon_sayisi

            # Bir kolonla kolonlar arası mesafe hesaplanamaz.
            print("Kolon sayısı en az 2 olmalıdır.")
        except ValueError:
            # Tam sayı girilmezse kullanıcıdan yeniden istiyoruz.
            print("Lütfen tam sayı girin.")


# İki uçta bırakılacak payı alıp toplam uzunluğa göre doğruluyoruz.
def uc_payi_al(toplam_uzunluk):
    while True:
        try:
            metin = input("Her iki uçta bırakılacak eşit pay (m): ").replace(",", ".")
            uc_payi = float(metin)

            # Pay negatif olamaz ve iki uçtaki pay toplam uzunluğu aşamaz.
            if uc_payi >= 0 and 2 * uc_payi < toplam_uzunluk:
                return uc_payi

            print("Pay 0 veya daha büyük olmalı ve toplam uzunluğa sığmalıdır.")
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")


# Kolonlar arasındaki mesafeyi ve kolonların konumlarını hesaplıyoruz.
def yerlesimi_hesapla(toplam_uzunluk, kolon_sayisi, uc_payi):
    # İki uçta bırakılan payı toplam uzunluktan çıkarıyoruz.
    kullanilabilir_uzunluk = toplam_uzunluk - 2 * uc_payi

    # Kolonların arasındaki boşluk sayısı kolon sayısından bir eksiktir.
    aralik_sayisi = kolon_sayisi - 1

    # Kullanılabilir uzunluğu aralık sayısına bölüyoruz.
    aralik = kullanilabilir_uzunluk / aralik_sayisi

    # Her kolonun başlangıç noktasından uzaklığını bir listede tutuyoruz.
    konumlar = []
    for sira in range(kolon_sayisi):
        konum = uc_payi + sira * aralik
        konumlar.append(konum)

    # Bir hesaplamanın bilgilerini sözlükte bir araya getiriyoruz.
    sonuc = {
        "toplam_uzunluk": toplam_uzunluk,
        "kolon_sayisi": kolon_sayisi,
        "uc_payi": uc_payi,
        "aralik": aralik,
        "konumlar": konumlar,
    }

    return sonuc


# Hesaplama sonucunu ekranda okunaklı biçimde gösteriyoruz.
def sonucu_goster(sonuc):
    print("\nHesaplama sonucu")
    print(f"Kolonlar arasındaki mesafe: {sonuc['aralik']:.2f} m")
    print("Kolonların başlangıç noktasından konumları:")

    # Listedeki her kolonun sırasını ve konumunu gösteriyoruz.
    for sira, konum in enumerate(sonuc["konumlar"], start=1):
        print(f"{sira}. kolon: {konum:.2f} m")


# Bu oturumdaki bütün sonuçları CSV dosyasına kaydediyoruz.
def csv_kaydet(sonuclar):
    dosya_adi = "kolon_araligi_sonuclari.csv"

    # Dosyayı oluşturup CSV satırlarını yazıyoruz.
    with open(dosya_adi, "w", newline="", encoding="utf-8-sig") as dosya:
        yazici = csv.writer(dosya, delimiter=";")

        # İlk satıra sütun başlıklarını yazıyoruz.
        yazici.writerow([
            "Toplam uzunluk (m)",
            "Kolon sayısı",
            "Uç payı (m)",
            "Kolonlar arası mesafe (m)",
            "Kolon konumları (m)",
        ])

        # Listedeki her hesaplamayı ayrı bir satıra yazıyoruz.
        for sonuc in sonuclar:
            konum_metni = " | ".join(
                f"{konum:.2f}" for konum in sonuc["konumlar"]
            )
            yazici.writerow([
                f"{sonuc['toplam_uzunluk']:.2f}",
                sonuc["kolon_sayisi"],
                f"{sonuc['uc_payi']:.2f}",
                f"{sonuc['aralik']:.2f}",
                konum_metni,
            ])

    print(f"\nSonuçlar {dosya_adi} dosyasına kaydedildi.")


# Programı başlatıp kullanıcıya hesaplamaları tekrar etme seçeneği veriyoruz.
def main():
    sonuclar = []

    print("Eşit kolon aralığı hesaplayıcısına hoş geldiniz.")
    print("Bu program yalnızca verilen ölçüler arasında eşit mesafe hesaplar.")

    while True:
        toplam_uzunluk = pozitif_sayi_al("Toplam uzunluk (m): ")
        kolon_sayisi = kolon_sayisi_al()
        uc_payi = uc_payi_al(toplam_uzunluk)

        sonuc = yerlesimi_hesapla(
            toplam_uzunluk,
            kolon_sayisi,
            uc_payi,
        )

        sonucu_goster(sonuc)
        sonuclar.append(sonuc)

        # Kullanıcıdan yeni hesaplama isteyip istemediğini öğreniyoruz.
        while True:
            devam = input("\nBaşka bir hesaplama yapalım mı? (e/h): ")
            devam = devam.strip().lower()

            if devam == "e":
                break
            elif devam == "h":
                csv_kaydet(sonuclar)
                return
            else:
                print("Lütfen e (evet) veya h (hayır) girin.")


# Programı çalıştırıyoruz.
main()