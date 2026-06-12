import random
import time
import tracemalloc
import csv
import matplotlib.pyplot as plt


# 11 basamaklı rastgele tam sayılardan dizi oluşturma
def rastgele_dizi_olustur(n):
    return [random.randint(10_000_000_000, 99_999_999_999) for _ in range(n)]


# 1. Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        degisti = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                degisti = True
        if not degisti:
            break
    return arr


# 2. Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr


# 3. Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        anahtar = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > anahtar:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = anahtar
    return arr


# 4. Merge Sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    orta = len(arr) // 2
    sol = merge_sort(arr[:orta])
    sag = merge_sort(arr[orta:])

    return merge(sol, sag)


def merge(sol, sag):
    sonuc = []
    i = j = 0

    while i < len(sol) and j < len(sag):
        if sol[i] <= sag[j]:
            sonuc.append(sol[i])
            i += 1
        else:
            sonuc.append(sag[j])
            j += 1

    sonuc.extend(sol[i:])
    sonuc.extend(sag[j:])
    return sonuc


# 5. Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    sol = [x for x in arr if x < pivot]
    orta = [x for x in arr if x == pivot]
    sag = [x for x in arr if x > pivot]

    return quick_sort(sol) + orta + quick_sort(sag)


# 6. Heap Sort
def heap_sort(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


def heapify(arr, n, i):
    en_buyuk = i
    sol = 2 * i + 1
    sag = 2 * i + 2

    if sol < n and arr[sol] > arr[en_buyuk]:
        en_buyuk = sol

    if sag < n and arr[sag] > arr[en_buyuk]:
        en_buyuk = sag

    if en_buyuk != i:
        arr[i], arr[en_buyuk] = arr[en_buyuk], arr[i]
        heapify(arr, n, en_buyuk)


# 7. Radix Sort
def radix_sort(arr):
    if len(arr) == 0:
        return arr

    max_sayi = max(arr)
    basamak = 1

    while max_sayi // basamak > 0:
        counting_sort(arr, basamak)
        basamak *= 10

    return arr

#sayıları ilgili basamağa göre sıralıyor(radix)
def counting_sort(arr, basamak):
    n = len(arr)
    sonuc = [0] * n
    sayac = [0] * 10

    for i in range(n):
        indeks = arr[i] // basamak
        sayac[indeks % 10] += 1

    for i in range(1, 10):
        sayac[i] += sayac[i - 1]

    i = n - 1
    while i >= 0:
        indeks = arr[i] // basamak
        sonuc[sayac[indeks % 10] - 1] = arr[i]
        sayac[indeks % 10] -= 1
        i -= 1

    for i in range(n):
        arr[i] = sonuc[i]


# Algoritmanın süresini ve bellek kullanımını ölçme
def performans_olc(algoritma, dizi):
    kopya = dizi.copy()

    tracemalloc.start()
    baslangic = time.perf_counter()

    sirali = algoritma(kopya)

    bitis = time.perf_counter()
    mevcut_bellek, tepe_bellek = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    sure = bitis - baslangic
    bellek_kb = tepe_bellek / 1024

    # Sıralama doğru mu kontrolü
    dogru_mu = sirali == sorted(dizi)

    return sure, bellek_kb, dogru_mu


def main():
    random.seed(42)

    veri_boyutlari = [1000, 10000, 100000, 1000000]

    algoritmalar = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Heap Sort": heap_sort,
        "Radix Sort": radix_sort
    }

    # O(n²) algoritmaları büyük veri boyutlarında çalıştırmıyoruz
    calisma_plani = {
        "Bubble Sort": [1000, 10000],
        "Selection Sort": [1000, 10000],
        "Insertion Sort": [1000, 10000],
        "Merge Sort": [1000, 10000, 100000, 1000000],
        "Quick Sort": [1000, 10000, 100000, 1000000],
        "Heap Sort": [1000, 10000, 100000, 1000000],
        "Radix Sort": [1000, 10000, 100000, 1000000]
    }

    sonuclar = []

    for boyut in veri_boyutlari:
        print(f"\n{boyut} elemanlı veri seti oluşturuluyor...")
        ana_dizi = rastgele_dizi_olustur(boyut)

        for algoritma_adi, algoritma_fonksiyonu in algoritmalar.items():
            if boyut not in calisma_plani[algoritma_adi]:
                print(f"{algoritma_adi} - {boyut}: Çalıştırılmadı")
                sonuclar.append([algoritma_adi, boyut, "Çalıştırılmadı", "Çalıştırılmadı", "Gerekçe: O(n²) olduğu için çok uzun sürer"])
                continue

            print(f"{algoritma_adi} - {boyut} çalıştırılıyor...")

            sure, bellek, dogru_mu = performans_olc(algoritma_fonksiyonu, ana_dizi)

            sonuclar.append([
                algoritma_adi,
                boyut,
                round(sure, 6),
                round(bellek, 2),
                "Doğru" if dogru_mu else "Hatalı"
            ])

            print(f"  Süre: {sure:.6f} sn | Bellek: {bellek:.2f} KB | Sonuç: {'Doğru' if dogru_mu else 'Hatalı'}")

    # CSV dosyasına kaydetme
    with open("sonuc_tablosu.csv", "w", newline="", encoding="utf-8-sig") as dosya:
        yazici = csv.writer(dosya)
        yazici.writerow(["Algoritma", "Veri Boyutu", "Çalışma Süresi (sn)", "Bellek Kullanımı (KB)", "Durum"])
        yazici.writerows(sonuclar)

    print("\nSonuçlar sonuc_tablosu.csv dosyasına kaydedildi.")

    # Grafik için sadece çalıştırılan sonuçları alma
    calisan_sonuclar = [s for s in sonuclar if s[2] != "Çalıştırılmadı"]

    # 1. Grafik: Veri boyutuna göre çalışma süresi
    plt.figure(figsize=(10, 6))

    for algoritma_adi in algoritmalar.keys():
        x = []
        y = []
        for sonuc in calisan_sonuclar:
            if sonuc[0] == algoritma_adi:
                x.append(sonuc[1])
                y.append(sonuc[2])

        if x:
            plt.plot(x, y, marker="o", label=algoritma_adi)

    plt.xlabel("Veri Boyutu")
    plt.ylabel("Çalışma Süresi (sn)")
    plt.title("Veri Boyutuna Göre Çalışma Süresi")
    plt.xscale("log")
    plt.yscale("log")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("calisma_suresi_grafigi.png", dpi=300)
    plt.show()

    # 2. Grafik: Algoritmalara göre bellek kullanımı
    plt.figure(figsize=(10, 6))

    algoritma_isimleri = []
    ortalama_bellekler = []

    for algoritma_adi in algoritmalar.keys():
        bellekler = [sonuc[3] for sonuc in calisan_sonuclar if sonuc[0] == algoritma_adi]
        if bellekler:
            algoritma_isimleri.append(algoritma_adi)
            ortalama_bellekler.append(sum(bellekler) / len(bellekler))

    plt.bar(algoritma_isimleri, ortalama_bellekler)
    plt.xlabel("Algoritmalar")
    plt.ylabel("Ortalama Bellek Kullanımı (KB)")
    plt.title("Algoritmalara Göre Ortalama Bellek Kullanımı")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("bellek_kullanimi_grafigi.png", dpi=300)
    plt.show()

    print("Grafikler oluşturuldu:")
    print("- calisma_suresi_grafigi.png")
    print("- bellek_kullanimi_grafigi.png")


if __name__ == "__main__":
    main()
