nama = ["Ghani", "Lia", "Alin"]

nilai = [
    [65, 70, 95, 80],
    [90, 55, 84, 69],
    [57, 82, 63, 77]
]

rataMhs = [0] * 3
rataMK = [0] * 4

for i in range(3):
    total = 0
    for j in range(4):
        total += nilai[i][j]
    rataMhs[i] = total / 4

nilaiTerbesar = rataMhs[0]
namaTerbaik = nama[0]

for i in range(1, 3):
    if rataMhs[i] > nilaiTerbesar:
        nilaiTerbesar = rataMhs[i]
        namaTerbaik = nama[i]

for j in range(4):
    total = 0
    for i in range(3):
        total += nilai[i][j]
    rataMK[j] = total / 3

nilaiTerkecil = rataMK[0]
mk = 1

for j in range(1, 4):
    if rataMK[j] < nilaiTerkecil:
        nilaiTerkecil = rataMK[j]
        mk = j + 1

print("Mahasiswa Terpintar:", namaTerbaik, "(Nilai:", nilaiTerbesar, ")")
print("Mata Kuliah Nilai Terkecil: MK", mk, "(Nilai:", nilaiTerkecil, ")")