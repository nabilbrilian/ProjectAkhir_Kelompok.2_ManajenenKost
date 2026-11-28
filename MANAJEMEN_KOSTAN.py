# FUNGSI VALIDASI INPUT
def input_pilihan(pesan, minimal, maksimal):
    while True:
        try:
            pilihan = int(input(pesan))
            if pilihan < minimal or pilihan > maksimal:
                print("Pilihan tidak tersedia!")
                print("Silakan masukkan pilihan yang benar.")
            else:
                return pilihan
        except ValueError:
            print("Input harus berupa angka!")

#FUNGSI INPUT DIGIT
def input_digit(pesan, minimal, maksimal):
    while True:
        angka = input(pesan)
        if not angka.isdigit():
            print("Input harus berupa angka!")
        elif len(angka) < minimal or len(angka) > maksimal:
            print("Jumlah digit harus", minimal, "sampai", maksimal, "angka!")
        else:
            return angka

#FUNGSI INPUT TEKS
def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks == "":
            print("Input tidak boleh kosong!")
        else:
            return teks

#FITUR TAGIHAN OTOMATIS
def buat_tagihan_otomatis(id_penghuni, bulan_awal, jumlah_bulan, harga):
    for i in range(jumlah_bulan):
        bulan = (bulan_awal - 1 + i) % 12 + 1
        tagihan.append({
            "id_penghuni": id_penghuni,
            "bulan": bulan,
            "jumlah": harga,
            "terbayar": 0
        })

# FITUR MENU UTAMA
def menu_utama():
    while True:
        print("\n========================================")
        print("       SISTEM MANAJEMEN KOS-KOSAN")
        print("========================================")
        print("1. Admin")
        print("2. User")
        print("3. Keluar")
        print("========================================")

        pilihan = input_pilihan("Masukkan pilihan: ", 1, 3)
        if pilihan == 1:
            login_admin()
        elif pilihan == 2:
            menu_user()
        elif pilihan == 3:
            print("\nTerima kasih telah menggunakan sistem!")
            break

# FITUR LOGIN ADMIN
def login_admin():
    print("\n========================================")
    print("              LOGIN ADMIN")
    print("========================================")

    username = input_teks("Masukkan Username: ")
    password = input_teks("Masukkan Password: ")
    if username == username_admin and password == password_admin:
        print("\nLogin berhasil!")
        menu_admin()
    else:
        print("\nUsername atau password salah!")

# FITUR MENU ADMIN
def menu_admin():
    while True:
        print("\n========================================")
        print("                MENU ADMIN")
        print("========================================")
        print("1. Data Kamar")
        print("2. Data Penghuni")
        print("3. Tambah Penghuni")
        print("4. Check-in Penghuni")
        print("5. Check-out Penghuni")
        print("6. Kelola Tagihan Bulanan")
        print("7. Riwayat Pembayaran")
        print("8. Daftar Penunggak")
        print("9. Rekap Pemasukan dan Pengeluaran")
        print("10. Laporan Kos")
        print("11. Kelola Keluhan / Perbaikan Kamar")
        print("12. Keluar")
        print("========================================")

        pilihan = input_pilihan("Masukkan pilihan: ", 1, 12)
        if pilihan == 12:
            print("\nKembali ke menu utama.")
            break
        elif pilihan == 1:
            data_kamar()
        elif pilihan == 2:
            data_penghuni()
        elif pilihan == 3:
            tambah_penghuni()
        elif pilihan == 4:
            check_in()
        elif pilihan == 5:
            check_out()
        elif pilihan == 6:
            kelola_tagihan()
        elif pilihan == 7:
            riwayat()
        elif pilihan == 8:
            daftar_penunggak()
        elif pilihan == 9:
            rekap_keuangan()
        elif pilihan == 10:
            laporan_kos()
        elif pilihan == 11:
            kelola_keluhan()

# FITUR MENU USER
def menu_user():
    while True:
        print("\n========================================")
        print("                 MENU USER")
        print("========================================")
        print("1. Calon Penghuni")
        print("2. Penghuni Terdaftar")
        print("3. Kembali")
        print("========================================")

        pilihan = input_pilihan("Masukkan pilihan: ", 1, 3)

        if pilihan == 1:
            menu_calon_penghuni()
        elif pilihan == 2:
            login_user()
        elif pilihan == 3:
            break

# FITUR MENU CALON PENGHUNI
def menu_calon_penghuni():
    while True:
        print("\n========================================")
        print("           MENU CALON PENGHUNI")
        print("========================================")
        print("1. Lihat Daftar Kamar Tersedia")
        print("2. Ajukan Pendaftaran Kos")
        print("3. Kembali")
        print("========================================")

        pilihan = input_pilihan("Masukkan pilihan: ", 1, 3)
        if pilihan == 1:
            kamar_tersedia()
        elif pilihan == 2:
            ajukan_pendaftaran()
        elif pilihan == 3:
            break

# FITUR LOGIN PENGHUNI
def login_user():
    print("\n========================================")
    print("             LOGIN PENGHUNI")
    print("========================================")

    id_penghuni = input_teks("Masukkan ID Penghuni: ").upper()
    if id_penghuni in penghuni:
        if penghuni[id_penghuni]["status"] == "Aktif":
            print("\nLogin berhasil!")
            menu_penghuni(id_penghuni)
        else:
            print("\nAkun belum berstatus sebagai penghuni aktif.")
    else:
        print("\nID penghuni tidak ditemukan!")

# FITUR MENU PENGHUNI
def menu_penghuni(id_penghuni):
    while True:
        print("\n========================================")
        print("             MENU PENGHUNI")
        print("========================================")
        print("1. Lihat Daftar Kamar Tersedia")
        print("2. Informasi Kamar Saya")
        print("3. Pindah Kamar")
        print("4. Perpanjang Sewa")
        print("5. Informasi Tagihan Bulanan")
        print("6. Pembayaran Kos")
        print("7. Ajukan Keluhan / Perbaikan Kamar")
        print("8. Lihat Status Keluhan")
        print("9. Keluar")
        print("========================================")

        pilihan = input_pilihan("Masukkan pilihan: ", 1, 9)
        if pilihan == 9:
            print("\nBerhasil keluar dari menu penghuni.")
            break
        elif pilihan == 1:
            kamar_tersedia()
        elif pilihan == 2:
            info_kamar_saya(id_penghuni)
        elif pilihan == 3:
            pindah_kamar(id_penghuni)
        elif pilihan == 4:
            perpanjang_sewa(id_penghuni)
        elif pilihan == 5:
            lihat_tagihan(id_penghuni)
        elif pilihan == 6:
            bayar(id_penghuni)
        elif pilihan == 7:
            ajukan_keluhan(id_penghuni)
        elif pilihan == 8:
            status_keluhan(id_penghuni)


# DATA AWAL
nama_bulan = (
    "Januari", "Februari", "Maret", "April",
    "Mei", "Juni", "Juli", "Agustus",
    "September", "Oktober", "November", "Desember"
)
status_kamar = ("Tersedia", "Terisi")
metode_bayar = ("Online", "Offline")

# DATA ADMIN
username_admin = "marvelkost"
password_admin = "12345"

# DATA REKENING PEMILIK KOS
nama_pemilik = "Marvel Kost"
rekening_kos = {
    "BCA": "1234567890",
    "DANA": "081234567890"
}

# DATA KAMAR
kamar = {
    "A1": {"tipe": "Standar", "harga": 600000,
           "fasilitas": "Kasur, Lemari", "status": "Tersedia"},

    "A2": {"tipe": "Standar", "harga": 600000,
           "fasilitas": "Kasur, Lemari", "status": "Tersedia"},

    "B1": {"tipe": "AC", "harga": 850000,
           "fasilitas": "Kasur, Lemari, AC", "status": "Tersedia"},

    "B2": {"tipe": "AC", "harga": 850000,
           "fasilitas": "Kasur, Lemari, AC", "status": "Tersedia"},

    "C1": {"tipe": "VIP", "harga": 1200000,
           "fasilitas": "Kasur, Lemari, AC, Kamar Mandi Dalam",
           "status": "Tersedia"},

    "C2": {"tipe": "VIP", "harga": 1200000,
           "fasilitas": "Kasur, Lemari, AC, Kamar Mandi Dalam",
           "status": "Tersedia"}
}

# DATA PENGHUNI
penghuni = {}

# DATA PEMBAYARAN DAN KELUHAN
riwayat_pembayaran = []
tagihan = []
keluhan = []
pengeluaran = []

nomor_hp_terdaftar = set()

#FITUR MENU ADMIN
#DATA KAMAR 
def data_kamar():
    print("\n===== DATA KAMAR =====")
    terisi = 0
    for kode, data in kamar.items():
        if data["status"] == status_kamar[1]:
            terisi += 1
            nama = ""
            for id_penghuni, p in penghuni.items():
                if p["kamar"] == kode and p["status"] == "Aktif":
                    nama = p["nama"]
            print(kode, "-", data["status"], "- dihuni oleh", nama)
        else:
            print(kode, "-", data["status"])

    tersedia = len(kamar) - terisi
    print("Terisi:", terisi, "| Tersedia:", tersedia)

#DATA PENGHUNI
def data_penghuni():
    print("\n===== DATA PENGHUNI AKTIF =====")
    ada = False
    for id_penghuni, data in penghuni.items():
        if data["status"] == "Aktif":
            print(id_penghuni, "-", data["nama"], "- Kamar", data["kamar"],
                  "-", data["lama_sewa"], "bulan")
            ada = True

    if not ada:
        print("Belum ada penghuni aktif.")

#TAMBAH PENGHUNI 
def tambah_penghuni():
    print("\n===== TAMBAH PENGHUNI =====")
    id_penghuni = input_teks("Masukkan ID penghuni: ").upper()
    
    if id_penghuni in penghuni:
        print("ID penghuni sudah terdaftar!")
        return
    nama = input_teks("Masukkan Nama: ")
    no_hp = input_digit("Masukkan No HP: ", 10, 13)

    if no_hp in nomor_hp_terdaftar:
        print("Nomor HP sudah terdaftar!")
        return
    alamat = input_teks("Masukkan Alamat: ")
    
    penghuni[id_penghuni] = {
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat,
        "kamar": "-",
        "lama_sewa": 0,
        "status": "Belum Check-in"
    }

    nomor_hp_terdaftar.add(no_hp)
    print("\nPenghuni berhasil ditambahkan!")

#CHECK IN PENGHUNI
def check_in():
    print("\n===== CHECK-IN PENGHUNI =====")
    id_penghuni = input_teks("Masukkan ID penghuni: ").upper()

    if id_penghuni not in penghuni:
        print("Data penghuni tidak ditemukan!")
        return

    if penghuni[id_penghuni]["status"] == "Aktif":
        print("Penghuni sudah melakukan check-in!")
        return
    
    print("\nKamar yang tersedia:")
    for kode, data in kamar.items():
        if data["status"] == status_kamar[0]:
            print(kode, "-", data["tipe"], "- Rp", data["harga"])

    kode_kamar = input_teks("\nPilih Kode Kamar: ").upper()

    if kode_kamar not in kamar:
        print("Kode kamar tidak ditemukan!")
        return

    if kamar[kode_kamar]["status"] != status_kamar[0]:
        print("Kamar sudah ditempati!")
        return

    print("\nPilihan lama sewa:")
    print("1. 3 Bulan")
    print("2. 6 Bulan")
    print("3. 1 Tahun")
    pilih_lama = input_pilihan("Pilih lama sewa : ", 1, 3)

    if pilih_lama == 1:
        lama = 3
    elif pilih_lama == 2:
        lama = 6
    else:
        lama = 12
    bulan_masuk = input_pilihan("Bulan masuk (1-12): ", 1, 12)

    kamar[kode_kamar]["status"] = status_kamar[1]
    penghuni[id_penghuni]["kamar"] = kode_kamar
    penghuni[id_penghuni]["lama_sewa"] = lama
    penghuni[id_penghuni]["status"] = "Aktif"

    buat_tagihan_otomatis(id_penghuni, bulan_masuk, lama, kamar[kode_kamar]["harga"])

    print("\nCheck-in berhasil!")
    print("Nama Penghuni :", penghuni[id_penghuni]["nama"])
    print("Nomor Kamar   :", kode_kamar)
    print("Tagihan       :", lama, "bulan sudah dibuat, mulai", nama_bulan[bulan_masuk - 1])

#CHECK-OUT PENGHUNI
def check_out():
    print("\n===== CHECK OUT =====")

    id_penghuni = input_teks("Masukkan ID Penghuni : ")

    if id_penghuni not in penghuni:
        print("Data penghuni tidak ditemukan!")
        return

    if penghuni[id_penghuni]["status"] != "Aktif":
        print("Penghuni tidak sedang menempati kos!")
        return

    tunggakan = 0
    for t in tagihan:
        if t["id_penghuni"] == id_penghuni:
            tunggakan += sisa_tagihan(t)

    if tunggakan > 0:
        print("Tidak bisa check-out, masih menunggak", rupiah(tunggakan))
        return

    kode_kamar = penghuni[id_penghuni]["kamar"]
    kamar[kode_kamar]["status"] = status_kamar[0]

    penghuni[id_penghuni]["kamar"] = "-"
    penghuni[id_penghuni]["lama_sewa"] = 0
    penghuni[id_penghuni]["status"] = "Sudah Check-out"

    print("\nCheck-out berhasil!")
    print("Kamar", kode_kamar, "sekarang tersedia kembali.")

#KELOLA TAGIHAN BULANAN
def rupiah(angka):
    return "Rp " + format(angka, ",").replace(",", ".")

def sisa_tagihan(t):
    return t["jumlah"] - t["terbayar"]

def kelola_tagihan():
   lihat_tagihan()

def lihat_tagihan(id_filter=""):
    print("\n===== DAFTAR TAGIHAN =====")
    ada = False

    for t in tagihan:
        if id_filter != "" and t["id_penghuni"] != id_filter:
            continue

        sisa = sisa_tagihan(t)
        if sisa == 0:
            status = "Lunas"
        else:
            status = "Belum Lunas"

        print("------------------------------------")
        print("ID Penghuni :", t["id_penghuni"])
        print("Nama        :", penghuni[t["id_penghuni"]]["nama"])
        print("Bulan       :", nama_bulan[t["bulan"] - 1])
        print("Jumlah      :", rupiah(t["jumlah"]))
        print("Terbayar    :", rupiah(t["terbayar"]))
        print("Sisa        :", rupiah(sisa))
        print("Status      :", status)
        print("------------------------------------")
        ada = True

    if not ada:
        print("Belum ada tagihan.")

#RIWAYAT PEMBAYARAN
def riwayat():
    print("\n===== RIWAYAT PEMBAYARAN =====")
    total = 0
    for r in riwayat_pembayaran:
        print(r["id_penghuni"], "|", nama_bulan[r["bulan"] - 1], "|",
              rupiah(r["jumlah"]), "|", r["metode"])
        total += r["jumlah"]

    if total == 0:
        print("Belum ada riwayat pembayaran.")
    else:
        print("Total pembayaran :", rupiah(total))

#DAFTAR PENUNGGAK
def daftar_penunggak():
    print("\n===== DAFTAR PENUNGGAK =====")
    tunggakan = {}
    for t in tagihan:
        if sisa_tagihan(t) > 0:
            id_penghuni = t["id_penghuni"]
            tunggakan[id_penghuni] = tunggakan.get(id_penghuni, 0) + sisa_tagihan(t)

    if len(tunggakan) == 0:
        print("Tidak ada penunggak.")
        return

    for id_penghuni, jumlah in tunggakan.items():
        print(id_penghuni, "-", penghuni[id_penghuni]["nama"], ":", rupiah(jumlah))

#REKAP PEMASUKAN DAN PENGELUARAN
def rekap_keuangan():
    print("\n===== REKAP PEMASUKAN DAN PENGELUARAN =====")
    total_masuk = 0
    for r in riwayat_pembayaran:
        total_masuk += r["jumlah"]

    total_keluar = 0
    for p in pengeluaran:
        print("-", p["keterangan"], ":", rupiah(p["jumlah"]))
        total_keluar += p["jumlah"]

    print("Total pemasukan   :", rupiah(total_masuk))
    print("Total pengeluaran :", rupiah(total_keluar))
    print("Saldo             :", rupiah(total_masuk - total_keluar))

    print("\n1. Tambah Pengeluaran")
    print("2. Kembali")
    if input_pilihan("Masukkan pilihan: ", 1, 2) == 1:
        keterangan = input("Keterangan: ")
        jumlah = input_pilihan("Jumlah: Rp ", 1, 1000000000)
        pengeluaran.append({"keterangan": keterangan, "jumlah": jumlah})
        print("Pengeluaran berhasil dicatat!")

#LAPORAN KOS
def laporan_kos():
    print("\n===== LAPORAN KOS =====")
    terisi = 0
    for data in kamar.values():
        if data["status"] == status_kamar[1]:
            terisi += 1
    persen = terisi / len(kamar) * 100

    total_tagihan = 0
    total_terbayar = 0
    for t in tagihan:
        total_tagihan += t["jumlah"]
        total_terbayar += t["terbayar"]

    print("Kamar terisi    :", terisi, "dari", len(kamar))
    print("Tingkat hunian  :", round(persen, 1), "%")
    print("Total tagihan   :", rupiah(total_tagihan))
    print("Total terbayar  :", rupiah(total_terbayar))
    print("Total tunggakan :", rupiah(total_tagihan - total_terbayar))

    # pola: [X] = terisi, [ ] = kosong
    print("\nPola hunian kamar:")
    for tipe in ("Standar", "AC", "VIP"):
        print(tipe.ljust(8), ":", end=" ")
        for data in kamar.values():
            if data["tipe"] == tipe:
                print("[X]" if data["status"] == status_kamar[1] else "[ ]", end=" ")
        print()

#KELOLA KELUHAN / PERBAIKAN KAMAR
def kelola_keluhan():
    print("\n===== KELOLA KELUHAN / PERBAIKAN KAMAR =====")
    if len(keluhan) == 0:
        print("Belum ada keluhan.")
        return

    for k in keluhan:
        print(k["id"], "|", k["id_penghuni"], "| Kamar", k["kamar"], "|",
              k["isi"], "|", k["status"])

    status_baru = ("Diajukan", "Diproses", "Selesai")
    nomor = input_pilihan("Pilih no keluhan: ", 1, len(keluhan))
    print("1. Diajukan")
    print("2. Diproses")
    print("3. Selesai")
    pilih = input_pilihan("Ubah status menjadi: ", 1, 3)
    keluhan[nomor - 1]["status"] = status_baru[pilih - 1]
    print("Status keluhan berhasil diubah!")

#FITUR CALON PENGHUNI
#MELIHAT DAFTAR KAMAR TERSEDIA
def kamar_tersedia():
    print("\n===== DAFTAR KAMAR TERSEDIA =====")
    ada = False
    for kode, data in kamar.items():
        if data["status"] == status_kamar[0]:
            print(kode, "|", data["tipe"], "|", rupiah(data["harga"]), "|", data["fasilitas"])
            ada = True
    if not ada:
        print("Maaf, tidak ada kamar yang tersedia.")

#AJUKAN PENDAFTARAN
def ajukan_pendaftaran():
    print("\n===== AJUKAN PENDAFTARAN KOS =====")
    nama = input_teks("Masukkan Nama: ")
    no_hp = input_digit("Masukkan No HP: ", 10, 13)
    if no_hp == " ":
        print("No HP tidak boleh kosong!")

    if no_hp in nomor_hp_terdaftar:
        print("Nomor HP sudah terdaftar!")
        return
    alamat = input_teks("Masukkan Alamat: ")

    kamar_tersedia()
    kode_kamar = input_teks("\nPilih Kode Kamar: ").upper()
    if kode_kamar not in kamar or kamar[kode_kamar]["status"] != status_kamar[0]:
        print("Kamar tidak tersedia!")
        return

    print("\nPilihan lama sewa:")
    print("1. 3 Bulan")
    print("2. 6 Bulan")
    print("3. 1 Tahun")
    pilih_lama = input_pilihan("Pilih lama sewa : ", 1, 3)
    lama = 3 if pilih_lama == 1 else 6 if pilih_lama == 2 else 12
    bulan_masuk = input_pilihan("Bulan masuk (1-12): ", 1, 12)

    nomor = len(penghuni) + 1
    while "P" + str(nomor) in penghuni:
        nomor += 1
    id_penghuni = "P" + str(nomor)

    penghuni[id_penghuni] = {
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat,
        "kamar": kode_kamar,
        "lama_sewa": lama,
        "status": "Aktif"
    }
    kamar[kode_kamar]["status"] = status_kamar[1]
    nomor_hp_terdaftar.add(no_hp)

    buat_tagihan_otomatis(id_penghuni, bulan_masuk, lama, kamar[kode_kamar]["harga"])

    print("\nPendaftaran berhasil!")
    print("ID Penghuni Anda :", id_penghuni)
    print("Kamar            :", kode_kamar)
    print("Tagihan          :", lama, "bulan sudah dibuat, mulai", nama_bulan[bulan_masuk - 1])
    print("Silakan login di menu Penghuni Terdaftar untuk membayar.")

#FITUR PENGHUNI
#INFO KAMAR SAYA
def info_kamar_saya(id_penghuni):
    print("\n===== INFORMASI KAMAR SAYA =====")
    kode = penghuni[id_penghuni]["kamar"]
    lama = penghuni[id_penghuni]["lama_sewa"]
    print("Kode Kamar  :", kode)
    print("Tipe        :", kamar[kode]["tipe"])
    print("Harga       :", rupiah(kamar[kode]["harga"]), "/ bulan")
    print("Fasilitas   :", kamar[kode]["fasilitas"])
    print("Lama sewa   :", lama, "Bulan")
    print("Total biaya :", rupiah(kamar[kode]["harga"] * lama))

#PINDAH KAMAR
def pindah_kamar(id_penghuni):
    print("===== PINDAH KAMAR =====")

    kamar_lama = penghuni[id_penghuni]["kamar"]
    print("Kamar sekarang: ", kamar_lama)

    print("\nKamar yang tersedia:")
    for kode, data in kamar.items():
        if data["status"] == status_kamar[0]:
            print(kode, "-", data["tipe"], "- Rp", data["harga"])

    kamar_baru = input_teks("\nPindah ke kamar: ").upper()
    if kamar_baru not in kamar:
        print("Kode kamar tidak ditemukan!")
        return
    elif kamar[kamar_baru]["status"] == "Terisi":
        print("Kamar tidak tersedia!")
        return

    kamar[kamar_lama]["status"] = status_kamar[0]
    kamar[kamar_baru]["status"] = status_kamar[1]
    penghuni[id_penghuni]["kamar"] = kamar_baru
    for t in tagihan:
        if t["id_penghuni"] == id_penghuni and t["terbayar"] == 0:
            t["jumlah"] = kamar[kamar_baru]["harga"]

    print("\nBerhasil pindah dari", kamar_lama, "ke", kamar_baru)
    print("Tagihan berikutnya memakai harga Rp", kamar[kamar_baru]["harga"])

#PERPANJANG SEWA
def perpanjang_sewa(id_penghuni):
    print("===== PERPANJANG SEWA =====")
    print("Lama sewa sekarang :", penghuni[id_penghuni]["lama_sewa"], "bulan")
    print("\nPilihan perpanjangan:")
    print("1. 3 Bulan")
    print("2. 6 Bulan")
    print("3. 1 Tahun")
    pilih_lama = input_pilihan("Pilih lama perpanjangan : ", 1, 3)

    tambah = 3 if pilih_lama == 1 else 6 if pilih_lama == 2 else 12
    penghuni[id_penghuni]["lama_sewa"] += tambah

    bulan_akhir = 0
    for t in tagihan:
        if t["id_penghuni"] == id_penghuni:
            bulan_akhir = t["bulan"]
    harga = kamar[penghuni[id_penghuni]["kamar"]]["harga"]
    buat_tagihan_otomatis(id_penghuni, bulan_akhir % 12 + 1, tambah, harga)

    total = penghuni[id_penghuni]["lama_sewa"]
    tahun = total // 12
    bulan = total % 12
    teks_tahun = str(tahun) + " Tahun " if tahun > 0 else ""
    teks_bulan = str(bulan) + " Bulan" if bulan > 0 else ""

    print("\nSewa berhasil diperpanjang!")
    print("Total lama sewa :", (teks_tahun + teks_bulan).strip())

#PEMBAYARAN KOS
def bayar(id_penghuni):
    print("\n===== PEMBAYARAN KOS =====")
    belum_lunas = []

    for t in tagihan:
        if t["id_penghuni"] == id_penghuni and sisa_tagihan(t) > 0:
            belum_lunas.append(t)

    if len(belum_lunas) == 0:
        print("Tidak ada tagihan yang belum lunas.")
        return

    print("\nDaftar Tagihan:")
    total_tunggakan = 0

    for i in range(len(belum_lunas)):
        t = belum_lunas[i]
        sisa = sisa_tagihan(t)
        total_tunggakan += sisa

        print(i + 1, ".", nama_bulan[t["bulan"] - 1],
              "- Sisa", rupiah(sisa))

    print("\nTotal seluruh tunggakan:", rupiah(total_tunggakan))

    print("\nPilihan Pembayaran:")
    print("1. Bayar Satu Tagihan")
    print("2. Bayar Semua Tunggakan")

    pilih = input_pilihan("Pilih pembayaran: ", 1, 2)

    if pilih == 1:
        nomor_tagihan = input_pilihan(
            "Pilih nomor tagihan: ", 1, len(belum_lunas)
        )

        t = belum_lunas[nomor_tagihan - 1]
        nominal = sisa_tagihan(t)

        print("Nominal yang harus dibayar:", rupiah(nominal))

        jumlah = input_pilihan(
            "Masukkan jumlah pembayaran: Rp ", nominal, nominal
        )

        daftar_bayar = [{"tagihan": t, "jumlah": jumlah}]

    else:
        nominal = total_tunggakan

        print("\nTotal pembayaran semua tunggakan:", rupiah(nominal))

        jumlah = input_pilihan(
            "Masukkan jumlah pembayaran: Rp ", nominal, nominal
        )

        daftar_bayar = []

        for t in belum_lunas:
            daftar_bayar.append({
                "tagihan": t,
                "jumlah": sisa_tagihan(t)
            })

    print("\n1. Online")
    print("2. Offline")

    metode = metode_bayar[
        input_pilihan("Pilih metode: ", 1, 2) - 1
    ]

    if metode == metode_bayar[0]:
        print("\nSilakan transfer", rupiah(jumlah),
              "ke salah satu rekening berikut:")

        for nama_bank, nomor_rekening in rekening_kos.items():
            print("-", nama_bank, ":", nomor_rekening, "a.n.", nama_pemilik)

    else:
        print("\nSilakan bayar langsung ke admin kos sebesar",
              rupiah(jumlah))

    print("\n1. Sudah bayar")
    print("2. Batal")

    if input_pilihan("Pilih: ", 1, 2) == 2:
        print("Pembayaran dibatalkan.")
        return

    for data in daftar_bayar:
        t = data["tagihan"]
        jumlah_bayar = data["jumlah"]

        t["terbayar"] += jumlah_bayar

        riwayat_pembayaran.append({
            "id_penghuni": id_penghuni,
            "bulan": t["bulan"],
            "jumlah": jumlah_bayar,
            "metode": metode
        })

    print("\nPembayaran berhasil!")
    print("Total dibayar:", rupiah(jumlah))

    sisa_total = 0
    for t in tagihan:
        if t["id_penghuni"] == id_penghuni:
            sisa_total += sisa_tagihan(t)

    print("Sisa seluruh tagihan:", rupiah(sisa_total))



#KELUHAN
def ajukan_keluhan(id_penghuni):
    print("\n===== AJUKAN KELUHAN / PERBAIKAN KAMAR =====")

    isi = input("Tuliskan keluhan: ").strip()

    if isi == "":
        print("Keluhan tidak boleh kosong!")
        return

    keluhan.append({
        "id": len(keluhan) + 1,
        "id_penghuni": id_penghuni,
        "kamar": penghuni[id_penghuni]["kamar"],
        "isi": isi,
        "status": "Diajukan"
    })
    print("Keluhan berhasil diajukan!")

def status_keluhan(id_penghuni):
    print("\n===== STATUS KELUHAN =====")
    ada = False
    for k in keluhan:
        if k["id_penghuni"] == id_penghuni:
            print(k["id"], "|", k["isi"], "|", k["status"])
            ada = True
    if not ada:
        print("Belum ada keluhan yang diajukan.")

menu_utama()