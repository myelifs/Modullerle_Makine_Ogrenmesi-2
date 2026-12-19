"""girdi.py - Güvenli kullanıcı girişi (ADIM-3)"""


def sayi_al(mesaj, alt, ust):  # ADIM-3
    while True:
        metin = input(mesaj).strip()
        if metin.lstrip("-").isdigit():
            sayi = int(metin)
            if alt <= sayi <= ust:
                return sayi
        print("  Lütfen", alt, "ile", ust, "arasında bir tam sayı girin.")


def evet_mi(mesaj):  # ADIM-3
    while True:
        c = input(mesaj + " (e/h): ").strip().lower()
        if c == "e":
            return True
        if c == "h":
            return False
        print("  Lütfen e ya da h yazın.")


def gun_bilgisi_al():  # ADIM-3
    print("Yarın için bilgileri girin:")
    gun = sayi_al("Gün (1=Pzt ... 5=Cuma): ", 1, 5)
    sicaklik = sayi_al("Hava sıcaklığı (°C): ", -20, 45)
    sinav = 1 if evet_mi("Sınav haftası mı?") else 0
    ozel = 1 if evet_mi("Özel menü var mı?") else 0
    return [gun, sicaklik, sinav, ozel]
