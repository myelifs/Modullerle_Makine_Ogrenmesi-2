"""karsilastir.py - Tüm modellerin karşılaştırması (ADIM-8)"""
import modeller
import degerlendir


def tablo(x, y):  # ADIM-8
    liste = []
    for ad in modeller.ADLAR:
        mae, r2, _ = degerlendir.metrikler(ad, x, y)
        liste.append([mae, ad, r2])
    liste.sort()
    print("=== MODEL KARŞILAŞTIRMASI (birini dışarıda bırak) ===")
    print("   ", "Model".ljust(20), "MAE".rjust(6), "R²".rjust(7))
    sonuclar = {}
    for sira in range(len(liste)):
        mae, ad, r2 = liste[sira]
        print(str(sira + 1) + ".", ad.ljust(20), str(round(mae, 1)).rjust(6),
              str(round(r2, 3)).rjust(7))
        sonuclar[ad] = mae
    print("En iyi model:", liste[0][1])
    return sonuclar
