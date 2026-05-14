import heapq
from collections import Counter


# --- Huffman Ağacı için düğüm ---
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # heapq karşılaştırma için gerekli
    def __lt__(self, other):
        return self.freq < other.freq


def huffman_kodlari_olustur(metin):
    """Metinden Huffman kod tablosu üretir."""

    # 1. Her karakterin frekansını say
    frekans = Counter(metin)

    # 2. Min-heap (öncelik kuyruğu) oluştur
    heap = [Node(char, freq) for char, freq in frekans.items()]
    heapq.heapify(heap)

    # 3. Ağacı inşa et: en düşük frekanslı ikiliyi birleştir
    while len(heap) > 1:
        sol = heapq.heappop(heap)
        sag = heapq.heappop(heap)

        birlesik = Node(None, sol.freq + sag.freq)  # iç düğüm, karakteri yok
        birlesik.left = sol
        birlesik.right = sag

        heapq.heappush(heap, birlesik)

    # 4. Ağacı dolaşarak her karaktere bit kodu ata
    kodlar = {}

    def dolaş(dugum, mevcut_kod=""):
        if dugum is None:
            return
        if dugum.char is not None:  # yaprak düğüm = gerçek karakter
            kodlar[dugum.char] = mevcut_kod or "0"  # tek karakter varsa "0"
            return
        dolaş(dugum.left, mevcut_kod + "0")
        dolaş(dugum.right, mevcut_kod + "1")

    dolaş(heap[0])
    return kodlar


def karsilastir(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as f:
        metin = f.read()

    if not metin:
        print("Dosya boş!")
        return

    # --- Normal (sabit) kodlama ---
    # ASCII/UTF-8'de her karakter 8 bit varsayıyoruz
    normal_bit = len(metin) * 8

    # --- Huffman kodlama ---
    kodlar = huffman_kodlari_olustur(metin)
    huffman_bit = sum(len(kodlar[c]) for c in metin)

    # --- Sonuçları yazdır ---
    print(f"{'Karakter':<12} {'Frekans':<10} {'Normal':>8} {'Huffman':>10}")
    print("-" * 44)

    frekans = Counter(metin)
    for char, freq in sorted(frekans.items(), key=lambda x: -x[1]):
        gorunum = repr(char)  # \n gibi karakterleri okunabilir göster
        print(f"{gorunum:<12} {freq:<10} {'8 bit':>8} {len(kodlar[char]):>8} bit  →  {kodlar[char]}")

    print()
    print(f"Toplam karakter sayısı : {len(metin)}")
    print(f"Normal kodlama         : {normal_bit} bit  ({normal_bit / 8:.0f} byte)")
    print(f"Huffman kodlama        : {huffman_bit} bit  ({huffman_bit / 8:.1f} byte)")
    print(f"Sıkıştırma oranı       : %{(1 - huffman_bit / normal_bit) * 100:.1f} daha az yer")


# Kullanım:
karsilastir("cümle.txt")