from abc import ABC, abstractmethod

class koleksi(ABC):
    def __init__(self, judul, tahun_terbit, penerbit, kode):
        self.judul = judul 
        self.tahun_terbit = tahun_terbit
        self.penerbit = penerbit
        self.kode = kode

    @abstractmethod
    def info(self): 
        pass
    def tampilkan_info(self):
        print(
            f"kode koleksi: {self.kode}\n"
            f"judul: {self.judul}\n"
            f"tahun terbit: {self.tahun_terbit}\n" 
            f"penerbit: {self.penerbit}\n"
            f"pengarang: {self.pengarang}"
        )

class Buku(koleksi):
    def __init__(self, judul, tahun_terbit, penerbit, pengarang, kode, edisi):
        super().__init__(judul, tahun_terbit, penerbit, kode,)
        self.pengarang = pengarang
        self.edisi = edisi

    def info(self):
        print(
            f"kode koleksi: {self.kode}\n"
            f"judul: {self.judul}\n"
            f"tahun terbit: {self.tahun_terbit}\n" 
            f"penerbit: {self.penerbit}\n"
            f"pengarang: {self.pengarang}\n"
            f"edisi: {self.edisi}"
        )

class Majalah(koleksi):
    def __init__(self, judul, tahun_terbit, penerbit, kode, nomor_edisi):
        super().__init__(judul, tahun_terbit, penerbit, kode)
        self.nomor_edisi = nomor_edisi

    def info(self):
        print(
            f"kode koleksi: {self.kode}\n"
            f"judul: {self.judul}\n"
            f"tahun terbit: {self.tahun_terbit}\n" 
            f"penerbit: {self.penerbit}\n"
            f"nomor edisi: {self.nomor_edisi}"
        )

class Jurnal(koleksi):
    def __init__(self, judul, tahun_terbit, tanggal_terbit, penerbit, kode, bidang_studi, impact_factor):
        super().__init__(judul, tahun_terbit, penerbit, kode)
        self.bidang_studi = bidang_studi
        self.impact_factor = impact_factor

    def info(self):
        print(
            f"kode koleksi: {self.kode}\n"
            f"judul: {self.judul}\n"
            f"tahun terbit: {self.tahun_terbit}\n" 
            f"penerbit: {self.penerbit}\n"
            f"bidang studi: {self.bidang_studi}\n"
            f"impact factor: {self.impact_factor}"
        )

class DVD(koleksi):
    def __init__(self, judul, tahun_terbit, penerbit, kode, durasi):
        super().__init__(judul, tahun_terbit, penerbit, kode)
        self.durasi = durasi

    def info(self):
        print(
            f"kode koleksi: {self.kode}\n"
            f"judul: {self.judul}\n"
            f"tahun terbit: {self.tahun_terbit}\n" 
            f"penerbit: {self.penerbit}\n"
            f"durasi: {self.durasi} menit"
        )

# class KelolaKoleksi:

daftar_koleksi = []

def tambah_data():
    print ("pilih jenis koleksi yang ingin ditambahkan:")
    print("1. Buku")
    print("2. Majalah")
    print("3. Jurnal")
    print("4. DVD")
    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        judul = input("Judul: ")
        tahun_terbit = input("Tahun Terbit: ")
        penerbit = input("Penerbit: ")
        pengarang = input("Pengarang: ")
        kode = input("Kode Koleksi: ")
        edisi = input("Edisi: ")
        buku_baru = Buku(judul, tahun_terbit, penerbit, pengarang, kode, edisi)
        daftar_koleksi.append(buku_baru)
    elif pilihan == "2":
        judul = input("Judul: ")
        tahun_terbit = input("Tahun Terbit: ")
        penerbit = input("Penerbit: ")
        kode = input("Kode Koleksi: ")
        nomor_edisi = input("Nomor Edisi: ")
        majalah_baru = Majalah(judul, tahun_terbit, penerbit, kode, nomor_edisi,)
        daftar_koleksi.append(majalah_baru)  
    elif pilihan == "3":   
        judul = input("Judul: ")
        tahun_terbit = input("Tahun Terbit: ")
        tanggal_terbit = input("Tanggal Terbit: ")
        penerbit = input("Penerbit: ")
        kode = input("Kode Koleksi: ")
        bidang_studi = input("Bidang Studi: ")
        impact_factor = input("Impact Factor: ")
        jurnal_baru = Jurnal(judul, tahun_terbit, tanggal_terbit, penerbit, kode, bidang_studi, impact_factor)
        daftar_koleksi.append(jurnal_baru)
    elif pilihan == "4":
        judul = input("Judul: ")
        tahun_terbit = input("Tahun Terbit: ")
        penerbit = input("Penerbit: ")
        kode = input("Kode Koleksi: ")
        durasi = input("Durasi (menit): ")
        dvd_baru = DVD(judul, tahun_terbit, penerbit, kode, durasi)
        daftar_koleksi.append(dvd_baru)
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")

def tampilkan_koleksi():
    if not daftar_koleksi:
        print("Tidak ada koleksi yang tersedia.")
    else:
        for i, koleksi in enumerate(daftar_koleksi, start=1):
            print(f"Koleksi {i}:")
            koleksi.info()
            print("--------------------")

def hapus_koleksi():
    kode = input("Masukkan kode koleksi yang ingin dihapus: ")
    for koleksi in daftar_koleksi:
        if koleksi.kode == kode:
            daftar_koleksi.remove(koleksi)
            print(f"Koleksi dengan kode {kode} telah dihapus.")
            return
    print(f"Koleksi dengan kode {kode} tidak ditemukan.")

#hapus data
def hapus_data():
    kode = input("Masukkan kode koleksi yang ingin dihapus: ")
    for koleksi in daftar_koleksi:
        if koleksi.kode == kode:
            daftar_koleksi.remove(koleksi)
            print(f"Koleksi dengan kode {kode} telah dihapus.")
            return
    print(f"Koleksi dengan kode {kode} tidak ditemukan.")
    
while True:
    print("Menu:")
    print("1. Tambah koleksi")
    print("2. Tampilkan koleksi")
    print("3. Hapus Koleksi")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")
    if pilihan == "1":
        tambah_data()   
    elif pilihan == "2":
        tampilkan_koleksi()
    elif pilihan == "3":
        hapus_koleksi()
    elif pilihan == "4":
        for koleksi in daftar_koleksi:
            koleksi.info()
            print("--------------------")
    elif pilihan == "5":
        hapus_data()
    elif pilihan == "6":
        print("Terima kasih telah menggunakan program ini.")
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")