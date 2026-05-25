# Implementasi Algoritma Genetika untuk Knapsack Problem


## Daftar Isi
- [Pendahuluan](#pendahuluan)
- [Struktur Data & Parameter](#struktur-data--parameter)
- [Penjelasan Kode & Fungsi](#penjelasan-kode--fungsi)
  - [1. Inisialisasi Kromosom](#1-inisialisasi-kromosom)
  - [2. Perhitungan Fitness](#2-perhitungan-fitness)
  - [3. Seleksi Orang Tua (Selection)](#3-seleksi-orang-tua-selection)
  - [4. Rekombinasi (Crossover)](#4-rekombinasi-crossover)
  - [5. Mutasi (Mutation)](#5-mutasi-mutation)
  - [6. Alur Utama Algoritma (Main Loop)](#6-alur-utama-algoritma-main-loop)
- [Cara Menjalankan Program](#cara-menjalankan-program)
- [Contoh Output Program](#contoh-output-program)

---

## Pendahuluan

**Knapsack Problem** adalah permasalahan optimasi di mana kita harus memilih kombinasi barang yang memberikan keuntungan (*keuntungan/profit*) maksimal, tanpa melebihi batas kapasitas wadah (*kapasitas maksimal*). 

Pada program ini, masalah diselesaikan menggunakan pendekatan **Algoritma Genetika** dengan representasi kromosom biner:
*   Gen `1` berarti barang terpilih untuk dimasukkan ke dalam wadah.
*   Gen `0` berarti barang tidak terpilih.

---

## Struktur Data & Parameter

### 1. Data Barang & Kapasitas
Di awal program, didefinisikan daftar barang beserta keuntungan dan ukurannya, serta kapasitas maksimal wadah (*knapsack*).

```python
# DATA BARANG
barang = [
    {"nama": "Barang1", "keuntungan": 10, "ukuran": 5},
    {"nama": "Barang2", "keuntungan": 40, "ukuran": 4},
    {"nama": "Barang3", "keuntungan": 30, "ukuran": 6},
    {"nama": "Barang4", "keuntungan": 50, "ukuran": 3},
    {"nama": "Barang5", "keuntungan": 35, "ukuran": 7},
]

kapasitas_maksimal = 15
```

### 2. Parameter Genetika
Parameter ini menentukan ukuran populasi, jumlah iterasi generasi, dan probabilitas mutasi gen.

```python
# PARAMETER GENETIKA
POPULASI = 6          # Jumlah individu (kromosom) dalam satu generasi
GENERASI = 20          # Jumlah iterasi/perulangan pencarian
MUTATION_RATE = 0.2    # Probabilitas terjadinya mutasi pada anak (20%)
```

---

## Penjelasan Kode & Fungsi

Berikut adalah penjelasan baris demi baris dan fungsi yang digunakan dalam `main.py`:

### 1. Inisialisasi Kromosom (`buat_kromosom`)
Fungsi ini digunakan untuk membuat kromosom acak berbentuk list angka biner (`0` dan `1`) sepanjang jumlah barang yang tersedia.

```python
def buat_kromosom():
    return [random.randint(0, 1) for _ in range(len(barang))]
```
*   **Cara kerja**: Melakukan perulangan sebanyak jumlah barang (`len(barang)` = 5) dan memilih angka acak antara 0 atau 1 untuk setiap gen.
*   **Contoh output**: `[1, 0, 1, 1, 0]` (artinya memilih Barang1, Barang3, dan Barang4).

### 2. Perhitungan Fitness (`fitness`)
Fungsi fitness mengukur seberapa baik suatu solusi (kromosom) dalam memecahkan masalah.

```python
def fitness(kromosom):
    total_keuntungan = 0
    total_ukuran = 0

    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += barang[i]["keuntungan"]
            total_ukuran += barang[i]["ukuran"]

    # Jika melebihi kapasitas maka fitness = 0 (solusi tidak valid)
    if total_ukuran > kapasitas_maksimal:
        return 0

    return total_keuntungan
```
*   **Cara kerja**: 
    1. Melakukan iterasi pada kromosom. Jika gen bernilai `1`, maka keuntungan dan ukuran barang ke-`i` akan dijumlahkan.
    2. Jika total ukuran barang melebihi `kapasitas_maksimal` (15), fungsi langsung mengembalikan nilai `0` karena melanggar batasan kapasitas (solusi tidak valid).
    3. Jika masih dalam kapasitas, fungsi mengembalikan nilai `total_keuntungan` sebagai nilai kecocokan (fitness).

### 3. Seleksi Orang Tua (`roulette_wheel_selection`)
Menggunakan metode **Roulette Wheel Selection (RWS)** untuk memilih kromosom orang tua (*parent*) secara proporsional berdasarkan nilai fitness-nya. Kromosom dengan fitness lebih tinggi memiliki peluang lebih besar untuk terpilih.

```python
def roulette_wheel_selection(populasi):
    total_fitness = sum(fitness(k) for k in populasi)

    # Jika seluruh populasi memiliki fitness 0, pilih acak
    if total_fitness == 0:
        return random.choice(populasi)

    pick = random.uniform(0, total_fitness)
    current = 0

    for kromosom in populasi:
        current += fitness(kromosom)

        if current > pick:
            return kromosom
```
*   **Cara kerja**:
    1. Menghitung total nilai fitness dari seluruh populasi.
    2. Menghasilkan angka acak (`pick`) antara `0` hingga `total_fitness`.
    3. Melakukan akumulasi nilai fitness satu per satu. Saat akumulasi melewati angka `pick`, kromosom tersebut terpilih dan dikembalikan.

### 4. Rekombinasi / Silang Terang (`crossover`)
Fungsi ini melakukan perkawinan silang antara dua kromosom orang tua menggunakan metode **One-Point Crossover** untuk menghasilkan dua kromosom anak baru (*child*).

```python
def crossover(parent1, parent2):
    # Memilih titik potong acak dari indeks 1 hingga len - 1
    titik = random.randint(1, len(parent1) - 1)

    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]

    return child1, child2
```
*   **Cara Kerja**:
    *   Memilih satu indeks potongan acak.
    *   Menggabungkan bagian awal `parent1` dengan bagian akhir `parent2` untuk `child1`.
    *   Menggabungkan bagian awal `parent2` dengan bagian akhir `parent1` untuk `child2`.

### 5. Mutasi (`mutation`)
Fungsi ini memperkenalkan variasi genetik baru dengan menukar posisi dua gen dalam kromosom anak menggunakan metode **Swap Mutation** apabila memenuhi nilai acak di bawah `MUTATION_RATE`.

```python
def mutation(kromosom):
    if random.random() < MUTATION_RATE:

        i = random.randint(0, len(kromosom) - 1)
        j = random.randint(0, len(kromosom) - 1)

        # Tukar posisi gen (Swap Mutation)
        kromosom[i], kromosom[j] = kromosom[j], kromosom[i]

    return kromosom
```
*   **Cara Kerja**: Jika angka acak yang dihasilkan kurang dari `MUTATION_RATE` (0.2), maka dua indeks acak (`i` dan `j`) dipilih dan nilai gen pada kedua posisi tersebut ditukar (*swap*).

---

### 6. Alur Utama Algoritma (Main Loop)

Bagian ini mengintegrasikan seluruh tahapan algoritma genetika ke dalam suatu siklus perulangan generasi.

```python
# 1. Inisialisasi populasi awal secara acak
populasi = [buat_kromosom() for _ in range(POPULASI)]

# 2. Perulangan proses evolusi untuk setiap generasi
for generasi in range(GENERASI):
    populasi_baru = []

    # Membentuk populasi baru sejumlah ukuran POPULASI
    while len(populasi_baru) < POPULASI:
        # Seleksi parent
        parent1 = roulette_wheel_selection(populasi)
        parent2 = roulette_wheel_selection(populasi)

        # Crossover
        child1, child2 = crossover(parent1, parent2)

        # Mutasi
        child1 = mutation(child1)
        child2 = mutation(child2)

        populasi_baru.append(child1)
        populasi_baru.append(child2)

    # Memperbarui populasi saat ini dengan populasi baru
    populasi = populasi_baru[:POPULASI]

    # Menampilkan kromosom terbaik di setiap generasi
    terbaik = max(populasi, key=fitness)
    print(f"\nGenerasi {generasi + 1}")
    print("Kromosom Terbaik :", terbaik)
    print("Fitness :", fitness(terbaik))
```

### 7. Hasil Akhir Pencarian
Setelah semua generasi selesai dievaluasi, program mencari kromosom terbaik dari populasi generasi terakhir dan mencetak daftar barang terpilih beserta total keuntungan dan ukurannya.

```python
terbaik = max(populasi, key=fitness)

print("\n=================================")
print("HASIL AKHIR ALGORITMA GENETIKA")
print("=================================")
print("Kromosom Terbaik :", terbaik)

# ... mencetak daftar barang terpilih yang bernilai gen 1 ...
```

---

## Cara Menjalankan Program

1. Pastikan Anda telah menginstal **Python 3** di komputer Anda.
2. Buka terminal atau command prompt pada direktori proyek ini.
3. Jalankan perintah berikut:
   ```bash
   python main.py
   ```

---

## Contoh Output Program

Saat dijalankan, program akan menghasilkan output log perkembangan tiap generasi dan menampilkan hasil akhir barang terpilih seperti contoh di bawah ini:

```text
Generasi 1
Kromosom Terbaik : [0, 1, 0, 1, 0]
Fitness : 90

...

Generasi 20
Kromosom Terbaik : [0, 1, 1, 1, 0]
Fitness : 120

=================================
HASIL AKHIR ALGORITMA GENETIKA
=================================
Kromosom Terbaik : [0, 1, 1, 1, 0]

Barang Terpilih:
- Barang2
- Barang3
- Barang4

Total Ukuran     : 13
Total Keuntungan : 120
Fitness Terbaik  : 120
```
*(Catatan: Karena algoritma ini berbasis pencarian acak/heuristik, hasil barang terpilih mungkin sedikit bervariasi pada setiap kali Anda menjalankan program).*
