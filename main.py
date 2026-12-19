"""main.py - Kampüs Kafeteryası Asistanı (menülü ana program) (ADIM-9)"""
import veri
import kesif
import modeller
import model
import girdi
import degerlendir
import yogunluk
import gorsel
import karsilastir
import plan

x, y = veri.yukle()
etiket = veri.etiketler(y)
secili = "Doğrusal Regresyon"  # ADIM-9


def yarin_tahmini():  # ADIM-9
    m = model.egit(x, y, secili)
    if secili == "Doğrusal Regresyon":
        model.katsayilari_yazdir(m)
    bilgi = girdi.gun_bilgisi_al()
    kase = model.tahmin_et(m, bilgi[0], bilgi[1], bilgi[2], bilgi[3])
    print("Yarın yaklaşık", kase, "kase çorba hazırlayın (" + secili + ").")
    ym = yogunluk.egit(x, etiket)  # ADIM-6
    print("Yarının yoğun olma olasılığı: %" + str(yogunluk.yogun_olasiligi(ym, bilgi)))


def degerlendirme():  # ADIM-9
    t = degerlendir.rapor(secili, x, y)
    yogunluk.degerlendir(x, etiket)  # ADIM-6
    gorsel.gercek_tahmin(y, t, secili)  # ADIM-7


def haftalik():  # ADIM-10
    m = model.egit(x, y, secili)
    ym = yogunluk.egit(x, etiket)
    plan.haftalik_plan(m, ym)


while True:  # ADIM-9
    print()
    print("=== KAMPÜS KAFETERYASI ASİSTANI ===")
    print("Seçili model:", secili)
    print("1-Veri özeti 2-Model seç 3-Yarın tahmini 4-Değerlendirme 5-Karşılaştırma")
    print("6-Haftalık plan 0-Çıkış")
    secim = girdi.sayi_al("Seçiminiz: ", 0, 6)
    if secim == 1:
        kesif.rapor(x, y)
        gorsel.sicaklik_satis(x, y)  # ADIM-7
    elif secim == 2:
        secili = modeller.menu()
    elif secim == 3:
        yarin_tahmini()
    elif secim == 4:
        degerlendirme()
    elif secim == 5:
        sonuclar = karsilastir.tablo(x, y)
        gorsel.karsilastirma_grafigi(sonuclar)  # ADIM-8
    elif secim == 6:
        haftalik()
    elif secim == 0:
        print("Afiyet olsun!")
        break
