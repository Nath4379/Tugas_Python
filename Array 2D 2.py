# Daftar mahasiswa dan nilai
nama_mahasiswa = ["Asep", "Budi", "Cecep"]
nilai_mahasiswa = [
    [50, 70, 40, 80],   # Asep
    [78, 78, 80, 65],   # Budi
    [57, 88, 67, 69]    # Cecep
]

rata_rata_mahasiswa = [sum(nilai)/len(nilai) for nilai in nilai_mahasiswa]
index_tertinggi = rata_rata_mahasiswa.index(max(rata_rata_mahasiswa))

mk1_nilai = [nilai[0] for nilai in nilai_mahasiswa] 
rata_mk1 = sum(mk1_nilai)/len(mk1_nilai)

print(f"Mahasiswa Terpintar      : {nama_mahasiswa[index_tertinggi]} (Nilai: {rata_rata_mahasiswa[index_tertinggi]:.2f})")
print(f"Mata Kuliah MK1           : (Nilai: {rata_mk1:.2f})")