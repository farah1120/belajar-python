jumlah_mapel = int(input("Berapa mata pelajaran? "))

daftar_nilai = []

for i in range(1, jumlah_mapel + 1):
    nilai = float(input(f"Masukkan nilai mata pelajaran ke-{i}: "))
    daftar_nilai.append(nilai)

total   = sum(daftar_nilai)
banyak  = len(daftar_nilai)
rata    = total / banyak

print("\n==== HASIL NILAI ====")
for i, n in enumerate(daftar_nilai, 1):
    print(f"Mata pelajaran ke-{1} : {n}")

print(f"Nilai tertinggi         : {max(daftar_nilai)}")
print(f"Nilai terendah          : {min(daftar_nilai)}")
print(f"Rata-rata               : {rata:.2f}")

if rata >= 75:
    print("Status                : LULUS")
else:
    print("Status                : REMEDIAL")