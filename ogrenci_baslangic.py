
def alici_teklif(tur, ajan):
    """Alıcı kuralı: Her tur +artis, üst sınırı (max tutar) aşmamak için min()."""
    fiyat = ajan["ilk_teklif"] + (tur - 1) * ajan["artis"]
    return min(fiyat, ajan["sinir"])  # max tutar (üst sınır) -> min()


def satici_teklif(tur, ajan):
    """Satıcı kuralı: Her tur -indirim, alt sınırı (min tutar) geçmemek için max()."""
    fiyat = ajan["ilk_teklif"] - (tur - 1) * ajan["indirim"]
    return max(fiyat, ajan["sinir"])  # min tutar (alt sınır) -> max()


def pazarlik(alici, satici, maksimum_tur=5):
    """Eş zamanlı teklif verir; alıcı >= satıcı ise ortalama fiyatta anlaşır."""
    gecmis = []

    for tur in range(1, maksimum_tur + 1):
        alici_fiyat = alici_teklif(tur, alici)
        satici_fiyat = satici_teklif(tur, satici)

        print(f"Tur {tur}: Alıcı {alici_fiyat:.2f} TL  |  Satıcı {satici_fiyat:.2f} TL")
        gecmis.append({"tur": tur, "alici": alici_fiyat, "satici": satici_fiyat})

        if alici_fiyat >= satici_fiyat:
            anlasma_fiyati = (alici_fiyat + satici_fiyat) / 2
            print(f"ANLAŞMA! Tur: {tur}, Fiyat: {anlasma_fiyati:.2f} TL")
            return {"durum": "anlasma", "tur": tur, "fiyat": anlasma_fiyati, "gecmis": gecmis}

    print(f"ANLAŞMA YOK! {maksimum_tur} tur sonunda anlaşma sağlanamadı.")
    return {"durum": "anlasma_yok", "tur": None, "fiyat": None, "gecmis": gecmis}


if __name__ == "__main__":
    print("Ajan Modeli: Kural tabanlı ajanlar (rastgelelik yok)")
    print("Alıcı: +artis, max tutar (min) | Satıcı: -indirim, min tutar (max)\n")

    print("--- Senaryo A: Standart Pazarlık ---")
    alici_a = {"ilk_teklif": 60, "sinir": 100, "artis": 10}
    satici_a = {"ilk_teklif": 130, "sinir": 85, "indirim": 10}
    print("Sonuç:", pazarlik(alici_a, satici_a, maksimum_tur=5), "\n")

    print("--- Senaryo B: Uyuşmayan Sınırlar ---")
    alici_b = {"ilk_teklif": 60, "sinir": 80, "artis": 10}
    satici_b = {"ilk_teklif": 130, "sinir": 100, "indirim": 10}
    print("Sonuç:", pazarlik(alici_b, satici_b, maksimum_tur=5), "\n")

    print("--- Senaryo C: Yavaş Taviz ---")
    alici_c = {"ilk_teklif": 60, "sinir": 100, "artis": 2}
    satici_c = {"ilk_teklif": 130, "sinir": 85, "indirim": 2}
    print("Sonuç:", pazarlik(alici_c, satici_c, maksimum_tur=5), "\n")

    print("--- Senaryo D: Hızlı Taviz ---")
    alici_d = {"ilk_teklif": 60, "sinir": 100, "artis": 15}
    satici_d = {"ilk_teklif": 130, "sinir": 85, "indirim": 15}
    print("Sonuç:", pazarlik(alici_d, satici_d, maksimum_tur=5), "\n")
