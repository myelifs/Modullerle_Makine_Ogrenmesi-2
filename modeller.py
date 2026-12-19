"""modeller.py - Model listesi ve model üretici (ADIM-2, ADIM-5)"""
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ADLAR = ["Doğrusal Regresyon", "Karar Ağacı", "k-NN", "Rastgele Orman"]  # ADIM-5


def olustur(ad):  # ADIM-2
    if ad == "Doğrusal Regresyon":
        return LinearRegression()
    elif ad == "Karar Ağacı":  # ADIM-5
        return DecisionTreeRegressor(max_depth=3, random_state=0)
    elif ad == "k-NN":  # ADIM-5
        return make_pipeline(StandardScaler(), KNeighborsRegressor(n_neighbors=3))
    elif ad == "Rastgele Orman":  # ADIM-5
        return RandomForestRegressor(n_estimators=100, random_state=0)
    raise ValueError("Bilinmeyen model: " + ad)


def menu():  # ADIM-5
    import girdi
    for i in range(len(ADLAR)):
        print(" ", i + 1, "-", ADLAR[i])
    secim = girdi.sayi_al("Model seçin (1-" + str(len(ADLAR)) + "): ", 1, len(ADLAR))
    return ADLAR[secim - 1]
