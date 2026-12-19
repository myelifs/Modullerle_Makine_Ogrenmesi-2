"""veri.py - Kampüs kafeteryasının 24 günlük kayıtları (HAZIR VERİLİR)

Her gün: [gün, sıcaklık (°C), sınav haftası, özel menü, satılan çorba (kase)]
  gün        : 1 = Pazartesi ... 5 = Cuma
  sınav hft. : 1 = sınav haftası, 0 = normal hafta
  özel menü  : 1 = o gün özel menü vardı, 0 = yoktu
"""

GUNLER = [
    [1, 4, 0, 0, 178], [2, 6, 0, 0, 160], [3, 9, 0, 1, 165], [4, 12, 0, 0, 121],
    [5, 15, 0, 0, 86], [1, 18, 1, 0, 112], [2, 21, 1, 1, 117], [3, 24, 1, 0, 74],
    [4, 7, 1, 0, 191], [5, 10, 1, 0, 145], [1, 13, 0, 1, 130], [2, 16, 0, 0, 98],
    [3, 19, 0, 0, 91], [4, 22, 0, 0, 73], [5, 5, 0, 1, 161], [1, 8, 1, 0, 176],
    [2, 11, 1, 0, 153], [3, 14, 0, 0, 121], [4, 17, 0, 1, 106], [5, 20, 0, 0, 57],
    [1, 3, 0, 0, 181], [2, 25, 0, 0, 43], [3, 12, 0, 1, 147], [4, 9, 0, 0, 139],
]

GUN_ADLARI = {1: "Pazartesi", 2: "Salı", 3: "Çarşamba", 4: "Perşembe", 5: "Cuma"}
OZELLIKLER = ["gün", "sıcaklık", "sınav haftası", "özel menü"]
YOGUN_ESIK = 130          # 130 ve üstü kase satılan gün "yoğun" sayılır

def yukle():
    """Özellikleri (x) ve satışları (y) ayrı listeler olarak döndürür."""
    x = []
    y = []
    for g in GUNLER:
        x.append([g[0], g[1], g[2], g[3]])
        y.append(g[4])
    return x, y

def etiketler(satislar):
    """Her satışı 'yoğun' ya da 'sakin' etiketine çevirir."""
    sonuc = []
    for s in satislar:
        if s >= YOGUN_ESIK:
            sonuc.append("yoğun")
        else:
            sonuc.append("sakin")
    return sonuc

if __name__ == "__main__":
    x, y = yukle()
    print(len(x), "gün yüklendi. İlk gün:", x[0], "->", y[0], "kase")
