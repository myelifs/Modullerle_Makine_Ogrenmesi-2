"""kesif.py - Veri özeti ve grup ortalamaları (ADIM-1)"""
import veri


def ozet(x, y):  # ADIM-1
    print("=== KAMPÜS KAFETERYASI ASİSTANI ===")
    print("Gün sayısı     :", len(x))
    print("Ortalama satış :", round(sum(y) / len(y), 1), "kase")
    en_cok = y.index(max(y))  # ADIM-1
    en_az = y.index(min(y))  # ADIM-1
    print("En çok satış   :", y[en_cok], "kase (" + veri.GUN_ADLARI[x[en_cok][0]]
          + ",", str(x[en_cok][1]) + "°C)")
    print("En az satış    :", y[en_az], "kase (" + veri.GUN_ADLARI[x[en_az][0]]
          + ",", str(x[en_az][1]) + "°C)")


def grup_ortalamasi(x, y, sutun):  # ADIM-1
    toplam = {}
    adet = {}
    for i in range(len(x)):
        d = x[i][sutun]
        toplam[d] = toplam.get(d, 0) + y[i]
        adet[d] = adet.get(d, 0) + 1
    ort = {}
    for d in sorted(toplam):
        ort[d] = round(toplam[d] / adet[d], 1)
    return ort


def rapor(x, y):  # ADIM-1
    ozet(x, y)
    print("Sınav haftası (0/1) ortalaması:", grup_ortalamasi(x, y, 2))
    print("Özel menü (0/1) ortalaması    :", grup_ortalamasi(x, y, 3))
    gunler = grup_ortalamasi(x, y, 0)
    for g in gunler:
        print(" ", veri.GUN_ADLARI[g].ljust(10), gunler[g], "kase")
