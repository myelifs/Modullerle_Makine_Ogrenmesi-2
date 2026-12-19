"""degerlendir.py - Birini dışarıda bırak ile ölçüm (ADIM-4)"""
from sklearn.metrics import mean_absolute_error, r2_score
import model


def loo_tahminler(ad, x, y):  # ADIM-4
    tahminler = []
    for i in range(len(x)):
        x_egitim = x[:i] + x[i + 1:]
        y_egitim = y[:i] + y[i + 1:]
        m = model.egit(x_egitim, y_egitim, ad)
        tahminler.append(float(m.predict([x[i]])[0]))
    return tahminler


def metrikler(ad, x, y):  # ADIM-4
    t = loo_tahminler(ad, x, y)
    return mean_absolute_error(y, t), r2_score(y, t), t


def rapor(ad, x, y):  # ADIM-4
    mae, r2, t = metrikler(ad, x, y)
    print("=== " + ad + " (birini dışarıda bırak) ===")
    print("Ortalama mutlak hata (MAE):", round(mae, 1), "kase")
    print("R²:", round(r2, 3))
    farklar = []
    for i in range(len(y)):
        farklar.append([abs(y[i] - t[i]), i])
    farklar.sort(reverse=True)
    print("En çok yanılınan 3 gün:")
    for fark, i in farklar[:3]:
        print(" ", str(i + 1) + ". gün: gerçek " + str(y[i]) + ", tahmin "
              + str(round(t[i])) + " (fark " + str(round(fark)) + ")")
    return t
