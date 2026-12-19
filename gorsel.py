"""gorsel.py - Tüm grafikler (ADIM-7, ADIM-8)

Bu dosyayı doğrudan çalıştırırsanız (F5 / python gorsel.py) bütün grafikleri üretir:
  sicaklik_satis.png, gercek_tahmin_<model>.png, karsilastirma.png, tum_modeller_2x2.png
main.py içinden ise tek tek fonksiyonlar çağrılır.
"""
import matplotlib.pyplot as plt


def _dosya_adi(ad):
    """'Karar Ağacı' -> 'Karar_Agaci' (dosya adı için)"""
    donusum = {"ğ": "g", "ı": "i", "ö": "o", "ü": "u", "ş": "s", "ç": "c",
               "Ğ": "G", "İ": "I", "Ö": "O", "Ü": "U", "Ş": "S", "Ç": "C", " ": "_"}
    for eski in donusum:
        ad = ad.replace(eski, donusum[eski])
    return ad


def sicaklik_satis(x, y):  # ADIM-7
    plt.figure(figsize=(6, 4))
    for i in range(len(x)):
        if x[i][2] == 1:
            plt.scatter(x[i][1], y[i], color="crimson", marker="s")
        else:
            plt.scatter(x[i][1], y[i], color="steelblue", marker="o")
    plt.title("Kırmızı kare: sınav haftası, mavi daire: normal hafta")
    plt.xlabel("Sıcaklık (°C)")
    plt.ylabel("Satılan çorba (kase)")
    plt.savefig("sicaklik_satis.png", dpi=100, bbox_inches="tight")  # ADIM-7
    plt.show()


def gercek_tahmin(y, t, ad):  # ADIM-7
    plt.figure(figsize=(5, 5))
    plt.scatter(y, t)
    plt.plot([40, 200], [40, 200], "--", color="gray")
    plt.title(ad)
    plt.xlabel("Gerçek satış")
    plt.ylabel("Tahmin (birini dışarıda bırak)")
    plt.savefig("gercek_tahmin_" + _dosya_adi(ad) + ".png", dpi=100, bbox_inches="tight")  # ADIM-7
    plt.show()


def karsilastirma_grafigi(sonuclar):  # ADIM-8
    adlar = list(sonuclar.keys())
    maeler = [sonuclar[a] for a in adlar]
    plt.figure(figsize=(7, 4))
    plt.barh(adlar, maeler, color="darkorange")
    for i in range(len(maeler)):
        plt.text(maeler[i] + 0.2, i, str(round(maeler[i], 1)), va="center")
    plt.title("Model karşılaştırması")
    plt.xlabel("MAE (kase) - küçük olan daha iyi")
    plt.savefig("karsilastirma.png", dpi=100, bbox_inches="tight")  # ADIM-8
    plt.show()


def tum_modeller(y, tahminler):  # ADIM-8
    """tahminler: {model adı: [tahmin listesi, mae, r2]} -> 2x2 özet grafik"""
    fig, eksenler = plt.subplots(2, 2, figsize=(9, 9))
    for eksen, ad in zip(eksenler.flat, tahminler):
        t, mae, r2 = tahminler[ad]
        eksen.scatter(y, t)
        eksen.plot([40, 200], [40, 200], "--", color="gray")
        eksen.set_title(ad + " (MAE " + str(round(mae, 1)) + ", R² " + str(round(r2, 3)) + ")")
        eksen.set_xlabel("Gerçek satış")
        eksen.set_ylabel("Tahmin")
    plt.tight_layout()
    plt.savefig("tum_modeller_2x2.png", dpi=100)  # ADIM-8
    plt.show()


def hepsi():  # ADIM-8
    """Tüm grafikleri sırayla üretir."""
    import veri
    import modeller
    import degerlendir
    x, y = veri.yukle()
    sicaklik_satis(x, y)
    sonuclar = {}
    tahminler = {}
    for ad in modeller.ADLAR:
        mae, r2, t = degerlendir.metrikler(ad, x, y)
        sonuclar[ad] = mae
        tahminler[ad] = [t, mae, r2]
        gercek_tahmin(y, t, ad)
    karsilastirma_grafigi(dict(sorted(sonuclar.items(), key=lambda k: k[1])))
    tum_modeller(y, tahminler)


if __name__ == "__main__":
    hepsi()