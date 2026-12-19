"""plan.py - Haftalık çorba planı (ADIM-10)"""
import veri
import model
import yogunluk

# [gün, sıcaklık, sınav haftası, özel menü]
HAFTA = [[1, 6, 0, 0], [2, 9, 0, 1], [3, 14, 0, 0], [4, 11, 1, 0], [5, 18, 1, 0]]


def haftalik_plan(m, ym, hafta=HAFTA):  # ADIM-10
    print("Gün".ljust(10), "°C".rjust(3), "Sınav".rjust(6), "Özel".rjust(5),
          "Çorba".rjust(6), "Yoğunluk")
    toplam = 0
    personel = []
    for g in hafta:
        kase = model.tahmin_et(m, g[0], g[1], g[2], g[3])
        olasilik = yogunluk.yogun_olasiligi(ym, g)
        toplam += kase
        ad = veri.GUN_ADLARI[g[0]]
        etiket = ""
        if olasilik >= 50:
            personel.append(ad)
            etiket = " yoğun"
        print(ad.ljust(10), str(g[1]).rjust(3),
              ("evet" if g[2] else "hayır").rjust(6),
              ("evet" if g[3] else "hayır").rjust(5),
              str(kase).rjust(6), " %" + str(olasilik) + etiket)
    print("Haftalık toplam:", toplam, "kase")
    print("Ek personel gereken (yoğun) günler:", personel)
