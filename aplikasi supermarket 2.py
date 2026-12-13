# Fungsi Akses Akun
def akses_akun():
    while True:
        kepunyaan_akun = input(
            "Apakah Anda memiliki akun? (ya/tidak): "
        ).lower()

        if kepunyaan_akun == "ya":
            print("Silakan masuk ke akun Anda.")

            if login():
                return True
            else:
                return False

        elif kepunyaan_akun == "tidak":
            registrasi()

            print("\nSilakan login dengan akun baru Anda.")

            if login():
                return True
            else:
                return False

        else:
            print("Pilihan tidak valid. Silakan jawab ya atau tidak.")

def login():
    with open('Akun Nasabah.txt', 'r') as file:
        akun_customer = {}

        for line in file:
            username, password = line.strip().split(': ')
            akun_customer[username] = password

    kesempatan_login = 2
    percobaan_login = 0

    while percobaan_login < kesempatan_login:
        input_login = input('\nMasukkan nama akun anda: ')
        input_password = input('Masukkan password: ')

        if input_login not in akun_customer:
            print('Maaf, nama akun tidak ditemukan.')
            percobaan_login += 1

        elif input_password != akun_customer[input_login]:
            print('Maaf, password salah.')
            percobaan_login += 1

        else:
            return True

    print('\nMaaf, percobaan login anda habis.')
    return False


def registrasi():
    username = input("Masukkan nama akun baru: ")
    password = input("Masukkan password baru: ")

    with open('Akun Nasabah.txt', 'a') as file:
        file.write(f"{username}: {password}\n")

    print("Akun berhasil dibuat!")
    return True

# Fungsi Lihat Barang
def lihat_barang():
    daftar_barang = {
            'mie goreng': {
                'stok': 30,
                'harga': 4000

            },
            'garam': {
                'stok': 50,
                'harga': 3000
            },
            'telor': {
                'stok': 80,
                'harga': 27000
            }
        }

    print(f"{'Nama Barang':<15} {'Stok':<8} {'Harga':<10}")
    print("-" * 35)
    
    for nama, detail in daftar_barang.items():
        print(f"{nama.title():<15} {detail['stok']:<8} Rp{detail['harga']:,}")
    return daftar_barang    

# Fungsi Keranjang Belanja
def keranjang(daftar_barang):
    keranjang_belanja = {}
    milih_barang = True
    input_jumlah = True
    
    while milih_barang:
        barang_dibeli = input("\nMasukkan nama barang yang ingin dibeli: ").lower()
            
        if barang_dibeli not in daftar_barang:
            print('Maaf, nama barang tidak tersedia.')
            continue
            
        input_jumlah = True
        while input_jumlah:
            jumlah_barang_dibeli = int(input("\nMasukkan jumlah barang yang ingin dibeli: "))
        
            if jumlah_barang_dibeli <= 0:
                print('Maaf, jumlah barang yang dibeli tidak valid.')
                continue
            elif jumlah_barang_dibeli <= daftar_barang[barang_dibeli]['stok']:
                if barang_dibeli in keranjang_belanja:
                    keranjang_belanja[barang_dibeli] += jumlah_barang_dibeli
                else:
                    keranjang_belanja[barang_dibeli] = jumlah_barang_dibeli
            
                daftar_barang[barang_dibeli]['stok'] -= jumlah_barang_dibeli
                input_jumlah = False
            else:
                print('Maaf, stok barang tidak mencukupi.')
            
                ubah_jumlah = input("Apakah Anda ingin mengubah jumlah pembelian? (y/n): ").lower()
                if ubah_jumlah == 'y':
                    continue
                else:
                    break
        
        for nama, detail in keranjang_belanja.items(): #Nampilin isi keranjang belanja
            print(f"{nama.title()}: {detail}")
        
        milih_lagi = input("\nApakah Anda ingin membeli barang lain? (y/n): ").lower()
        if milih_lagi != 'y':
            milih_barang = False
            
    return keranjang_belanja

# Fungsi Hitung Total
def hitung_total(keranjang_belanja, daftar_barang):
    total_harga = 0
    for nama, jumlah in keranjang_belanja.items():
        harga_barang = daftar_barang[nama]['harga']
        total_harga += harga_barang * jumlah
    
    print(f"\nTotal harga belanjaan Anda adalah: Rp{total_harga:,}")
    return total_harga

# Fungsi Halaman Utama
def halaman_utama():
    print("\nSelamat datang di aplikasi supermarket!")
    
    daftar_barang = lihat_barang()
    keranjang_belanja = keranjang(daftar_barang)
    total = hitung_total(keranjang_belanja, daftar_barang)

def main():
    punya_akun = akses_akun()
    if punya_akun:
        halaman_utama()

if __name__ == "__main__":
    main()