nama_file = "data_nilai.txt"


def tambah_data():
    print("\n-- Tambah Data Nilai --")
    nim = input("NIM: ").strip()
    nama = input("Nama: ").strip()

    try:
        nilai = float(input("Nilai: ").strip())
    except ValueError:
        print("Nilai harus berupa angka ya, data gagal disimpan.")
        return

    # pakai mode 'a' biar data lama gak kehapus
    with open(nama_file, "a", encoding="utf-8") as f:
        f.write(f"{nim},{nama},{nilai}\n")

    print("Data udah kesimpan ke", nama_file)


def lihat_data():
    print("\n-- Data Nilai Mahasiswa --")
    try:
        with open(nama_file, "r", encoding="utf-8") as f:
            baris_baris = f.readlines()
    except FileNotFoundError:
        print("File data_nilai.txt belum ada. Tambah data dulu ya.")
        return

    data_valid = []
    for baris in baris_baris:
        bersih = baris.strip()
        if not bersih:
            continue
        bagian = bersih.split(",")
        if len(bagian) < 3:
            continue
        nim = bagian[0].strip()
        nama = bagian[1].strip()
        try:
            nilai = float(bagian[2].strip())
        except ValueError:
            continue
        data_valid.append((nim, nama, nilai))

    if not data_valid:
        print("Belum ada data nilai yang valid di file.")
        return

    print(f"{'NIM':<15} | {'Nama':<20} | {'Nilai':>6}")
    print("-" * 47)
    total = 0
    for nim, nama, nilai in data_valid:
        print(f"{nim:<15} | {nama:<20} | {nilai:>6.2f}")
        total += nilai

    rata_rata = total / len(data_valid)
    print("-" * 47)
    print(f"Rata-rata nilai: {rata_rata:.2f}")


while True:
    print("\n=== MENU NILAI MAHASISWA ===")
    print("1. Tambah Data")
    print("2. Lihat Data")
    print("3. Keluar")

    pilih = input("Pilih (1-3): ").strip()

    if pilih == "1":
        tambah_data()
    elif pilih == "2":
        lihat_data()
    elif pilih == "3":
        print("Program selesai, dadah.")
        break
    else:
        print("Pilihan gak ada, coba 1-3.")