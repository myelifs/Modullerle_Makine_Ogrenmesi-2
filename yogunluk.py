"""yogunluk.py - Lojistik regresyon: yoğun / sakin (ADIM-6)"""
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix


def _yeni():
    return make_pipeline(StandardScaler(), LogisticRegression())


def egit(x, etiket):  # ADIM-6
    m = _yeni()
    m.fit(x, etiket)
    return m


def yogun_olasiligi(m, gun_bilgisi):  # ADIM-6
    p = m.predict_proba([gun_bilgisi])[0]
    sira = list(m.classes_).index("yoğun")
    return round(p[sira] * 100)


def degerlendir(x, etiket):  # ADIM-6
    tahminler = []
    for i in range(len(x)):
        m = egit(x[:i] + x[i + 1:], etiket[:i] + etiket[i + 1:])
        tahminler.append(m.predict([x[i]])[0])
    print("=== Yoğunluk tahmini: Lojistik Regresyon (birini dışarıda bırak) ===")
    print("Doğruluk:", round(accuracy_score(etiket, tahminler), 3))
    print("Karışıklık matrisi (satır: gerçek, sütun: tahmin) ['sakin', 'yoğun']")
    print(confusion_matrix(etiket, tahminler, labels=["sakin", "yoğun"]))
