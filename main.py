import random


# DATA BARANG


barang = [
    {"nama": "Barang1", "keuntungan": 10, "ukuran": 5},
    {"nama": "Barang2", "keuntungan": 40, "ukuran": 4},
    {"nama": "Barang3", "keuntungan": 30, "ukuran": 6},
    {"nama": "Barang4", "keuntungan": 50, "ukuran": 3},
    {"nama": "Barang5", "keuntungan": 35, "ukuran": 7},
]

kapasitas_maksimal = 15

# PARAMETER GENETIKA


POPULASI = 6
GENERASI = 20
MUTATION_RATE = 0.2

# MEMBUAT KROMOSOM ACAK


def buat_kromosom():
    return [random.randint(0, 1) for _ in range(len(barang))]


# HITUNG FITNESS


def fitness(kromosom):
    total_keuntungan = 0
    total_ukuran = 0

    for i in range(len(kromosom)):
        if kromosom[i] == 1:
            total_keuntungan += barang[i]["keuntungan"]
            total_ukuran += barang[i]["ukuran"]

    # Jika melebihi kapasitas maka fitness = 0
    if total_ukuran > kapasitas_maksimal:
        return 0

    return total_keuntungan


# ROULLETE WHEEL SELECTION (RWS)


def roulette_wheel_selection(populasi):
    total_fitness = sum(fitness(k) for k in populasi)

    if total_fitness == 0:
        return random.choice(populasi)

    pick = random.uniform(0, total_fitness)
    current = 0

    for kromosom in populasi:
        current += fitness(kromosom)

        if current > pick:
            return kromosom


# ONE POINT CROSSOVER


def crossover(parent1, parent2):
    titik = random.randint(1, len(parent1) - 1)

    child1 = parent1[:titik] + parent2[titik:]
    child2 = parent2[:titik] + parent1[titik:]

    return child1, child2


# SWAP MUTATION


def mutation(kromosom):
    if random.random() < MUTATION_RATE:

        i = random.randint(0, len(kromosom) - 1)
        j = random.randint(0, len(kromosom) - 1)

        # Tukar posisi gen
        kromosom[i], kromosom[j] = kromosom[j], kromosom[i]

    return kromosom


# MEMBUAT POPULASI AWAL


populasi = [buat_kromosom() for _ in range(POPULASI)]


# PROSES GENERASI


for generasi in range(GENERASI):

    populasi_baru = []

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

    populasi = populasi_baru[:POPULASI]

    # Menampilkan hasil tiap generasi
    terbaik = max(populasi, key=fitness)

    print(f"\nGenerasi {generasi + 1}")
    print("Kromosom Terbaik :", terbaik)
    print("Fitness :", fitness(terbaik))


terbaik = max(populasi, key=fitness)

print("\n=================================")
print("HASIL AKHIR ALGORITMA GENETIKA")
print("=================================")

print("Kromosom Terbaik :", terbaik)

total_keuntungan = 0
total_ukuran = 0

print("\nBarang Terpilih:")

for i in range(len(terbaik)):
    if terbaik[i] == 1:
        print("-", barang[i]["nama"])

        total_keuntungan += barang[i]["keuntungan"]
        total_ukuran += barang[i]["ukuran"]

print("\nTotal Ukuran     :", total_ukuran)
print("Total Keuntungan :", total_keuntungan)
print("Fitness Terbaik  :", fitness(terbaik))