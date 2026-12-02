# Author             = Kelompok 14
# Tanggal Pengerjaan = 23 - 28 November 2026

# Program Rekomendasi Spot Makan di ITB Jatinangor
# Deskripsi         = Program untuk menemukan tempat makan yang cocok berdasarkan preferensi pengguna


#Database
database_Berat      = [["GKU2", ["Bakmie Yamin", "Bakmie Jamur", "Bakmi Chili Oil"], [18000, 18000, 15000], "Kantin Street Food 2"],
                       ["GKU2", ["Batagor Kuah/Kering", "Indomie Goreng/Kuah + Telor", "Mie Baso"], [13000, 13000, 16000], "Kantin Street Food 1"],
                       ["GKU2", ["Nasi Sate Taichan", "Nasi Soto Ayam", "Nasi Ayam Bumbu Hitam"], [18000, 18000, 18000], "Kantin Khas Madura"],
                       ["Asrama",  ["Nasi Goreng Warga", "Nasi Goreng Minang"], [20000, 17000], "Kantin Warga"],
                       ["Asrama",  ["Nasi Ayam Cager Creamy Moza", "Chicken Steak"], [23000, 30000], "Kantin Cager"]]
database_Minuman     = [["GKU2", ["Espresso", "Americano"], [10000, 15000], "Lestari Jaya Coffee"],
                       ["Asrama",  ["Basic Tea", "Sweet Tea"], [3000, 6000], "Kantin Warga"],
                       ["Asrama",  ["Espresso", "Affogato"], [10000, 16000], "Jalan Sayang Coffee Roastery"],
                       ["Asrama",  ["Lemon Ice/Hot", "Yoghurt Mangga"], [10000, 13000], "Agronic"]]
database_Ringan      = [["Asrama",   ["French Fries", "Seblak"], [13000, 10000], "Kantin Menu Putih"],
                       ["Asrama",   ["Siomay Ayam", "Siomay Udang"], [18000, 18000], "Kantin Dimsum"]]
                       

database_jarak = [
    ["GKU1", "GKU1", 0],
    ["GKU1", "GKU2", 30],
    ["GKU1", "KOICHA", 70],
    ["GKU1", "Asrama", 120],

    ["GKU2", "GKU1", 30],
    ["GKU2", "GKU2", 0],
    ["GKU2", "KOICHA", 100],
    ["GKU2", "Asrama", 150],

    ["Asrama", "GKU1", 120],
    ["Asrama", "GKU2", 150],
    ["Asrama", "KOICHA", 50],
    ["Asrama", "Asrama", 0],

    ["KOICHA", "GKU1", 70],
    ["KOICHA", "GKU2", 100],
    ["KOICHA", "KOICHA", 0],
    ["KOICHA", "Asrama", 50],
]

#Fungsi
def tingkat_keramaian(jam_sekarang):
    if(08.00<=jam_sekarang<09.00):
        return "sepi"
    elif(09.00<=jam_sekarang<10.00):
        return "sedang"
    elif(10.00<jam_sekarang<=13.00):
        return "ramai"
    elif(13.00<jam_sekarang<=15.00):
        return "sedang"
    elif(15.00<jam_sekarang<=19.00):
        return "sepi"
    else:
        print("Semua kantin sedang tutup pada jam ini.")
        exit()

def keramaian_gedung(gedung):
    if(10.00<=jam_sekarang<=13.00):
        return 2
    elif(15.00<=jam_sekarang<=17.00):
        if(gedung == "GKU2"):
            return 2
        else:
            return 0
    else:
        ramai = tingkat_keramaian(jam_sekarang)
        if(ramai == "sepi"):
            return 0
        elif(ramai == "sedang"):
            return 1
        else:
            return 2

#INPUT
jam_sekarang    = float(input("Sekarang jam berapa(Jam.Menit, contoh 05.05)?\n"))
jenis_makanan   = str(input("Jenis makanan apa yang pengen dimakan (Berat/Ringan/Minuman)?\n"))
budget          = int(input("Budget max berapa?\nRp"))
posisi_sekarang = str(input("Sekarang posisi dimana (GKU1, GKU2, Asrama, atau KOICHA)?\n"))
kerelaan        = str(input("Kerelaan anda untuk jalan jauh? (Rela/Tidak Rela)\n"))

#Algoritma
database_pilihan = []
if(jenis_makanan == "Berat"):
  database_pilihan = database_Berat
elif(jenis_makanan == "Ringan"):
  database_pilihan = database_Ringan
elif(jenis_makanan == "Minuman"):
  database_pilihan = database_Minuman

Data_sortir_harga = []
cnti = 0
cntk = 0
for i in database_pilihan:
   cntk = 0
   for k in i[2]:
        if(k<=budget):
         Data_sortir_harga.append([cnti, cntk, k])
        cntk += 1
   cnti += 1

Data_rekomendasi = []
batas_jarak      = 50


if len(Data_sortir_harga) == 0:
    print("Tidak ada menu yang sesuai budget.")
else:
    for item in Data_sortir_harga:
        lokasi = database_pilihan[item[0]][0]
        nama_makanan = database_pilihan[item[0]][1][item[1]]
        harga = item[2]
        kantin = database_pilihan[item[0]][3]

        jarak = 0
        for j in database_jarak:
           if(j[0] == posisi_sekarang and j[1] == lokasi):
              jarak = j[2]
              break

        if(kerelaan == "Rela"):
           Data_rekomendasi.append([keramaian_gedung(lokasi), jarak, harga, nama_makanan, lokasi, kantin])
        elif(kerelaan == "Tidak Rela" and jarak <= batas_jarak):
           Data_rekomendasi.append([keramaian_gedung(lokasi), jarak, harga, nama_makanan, lokasi, kantin])

Data_rekomendasi.sort()



if len(Data_sortir_harga) == 0:
        pass
elif len(Data_rekomendasi) == 0:
        print("Ada menu masuk budget, tapi jaraknya kejauhan buat kamu.")
else:
        peringkat = 1
        print("\nUrutan Rekomendasi:")
        for rek in Data_rekomendasi:
             skor, jarak, harga, nama_makanan, lokasi, kantin = rek
             print(f"{peringkat}. {nama_makanan} di {kantin}, {lokasi} | Harga: Rp{harga} | Jarak: {jarak}")
             peringkat += 1