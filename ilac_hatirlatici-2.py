# Ada Boztepe
# GEP1316 Kodlama Okuryazarligi
# Akilli Ilac Hatirlatici

def ilac_adi_al():
    while True:
        ad = input("Ilac adi: ").strip()
        if ad:
            return ad
        print("Ilac adi bos birakilamaz!")


def kullanim_sayisi_al():
    while True:
        try:
            sayi = int(input("Gunluk kullanim sayisi (1-4): "))
            if 1 <= sayi <= 4:
                return sayi
            print("1 ile 4 arasinda bir sayi giriniz.")
        except ValueError:
            print("Lutfen tam sayi giriniz.")


def saat_al():
    while True:
        try:
            saat = int(input("Ilk kullanim saati (0-23): "))
            if 0 <= saat <= 23:
                return saat
            print("Saat 0-23 arasinda olmalidir.")
        except ValueError:
            print("Gecerli bir saat giriniz.")


def plan_olustur(ad, sayi, ilk_saat):
    aralik = 24 / sayi
    plan = []

    for i in range(sayi):
        dakika = int((ilk_saat + i * aralik) * 60) % 1440
        saat = dakika // 60
        dk = dakika % 60
        plan.append(f"{saat:02d}:{dk:02d}")

    return plan


def dosyaya_kaydet(ad, plan):
    with open("ilac_plani.txt", "a", encoding="utf-8") as dosya:
        dosya.write(f"Ilac: {ad}\n")
        dosya.write("Saatler: " + ", ".join(plan) + "\n\n")


print("=== AKILLI ILAC HATIRLATICI ===")
print("Hazirlayan: Ada Boztepe")
print("Bu uygulama egitim amaclidir.")
print("Gercek ilac kullaniminda doktor talimatina uyunuz.")

while True:
    ad = ilac_adi_al()
    sayi = kullanim_sayisi_al()
    ilk_saat = saat_al()

    plan = plan_olustur(ad, sayi, ilk_saat)

    print("\n--- ORNEK ILAC PLANI ---")
    print("Ilac:", ad)

    for i, saat in enumerate(plan, 1):
        print(f"{i}. kullanim: {saat}")

    dosyaya_kaydet(ad, plan)
    print("Plan ilac_plani.txt dosyasina kaydedildi.")

    devam = input("\nYeni plan olusturulsun mu? (E/H): ")

    if devam.strip().lower() != "e":
        print("Program sonlandirildi.")
        break
