"""model.py - Modeli eğitme, katsayıları okuma, tahmin (ADIM-2)"""
import veri
import modeller


def egit(x, y, ad="Doğrusal Regresyon"):  # ADIM-2
    m = modeller.olustur(ad)
    m.fit(x, y)
    return m


def katsayilari_yazdir(m):  # ADIM-2
    print("Başlangıç değeri:", round(m.intercept_, 1), "kase")
    for i in range(len(veri.OZELLIKLER)):
        k = m.coef_[i]
        yon = "artırıyor" if k >= 0 else "azaltıyor"
        print(" ", veri.OZELLIKLER[i], "1 birim artınca satışı",
              round(abs(k), 1), "kase", yon)


def tahmin_et(m, gun, sicaklik, sinav, ozel):  # ADIM-2
    t = round(m.predict([[gun, sicaklik, sinav, ozel]])[0])
    if t < 0:
        t = 0
    return int(t)
