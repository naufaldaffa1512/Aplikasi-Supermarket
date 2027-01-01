# =========================
# Fungsi Akses Akun
# =========================
def akses_akun():
    while True:
        kepunyaan_akun = input(
            "Apakah Anda memiliki akun? (ya/tidak): "
        ).lower()

        if kepunyaan_akun == "ya":
            print("\nSilakan masuk ke akun Anda.")

            if login():
                return True
            else:
                return False

        elif kepunyaan_akun == "tidak":
            registrasi()

            print("Silakan login dengan akun baru Anda.")

            if login():
                return True
            else:
                return False

        else:
            print("Pilihan tidak valid. Silakan jawab ya atau tidak.")


# ========================
# Fungsi Login Akun
# ========================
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


# ========================
# Fungsi Registrasi Akun
# ========================
def registrasi():
    with open('Akun Nasabah.txt', 'r') as file:
            akun_customer = {}
    
            for line in file:
                username, password = line.strip().split(': ')
                akun_customer[username] = password
    
    username = input("Masukkan nama akun baru: ")
    password = input("Masukkan password baru: ")
    
    while username in akun_customer:
        print("Maaf, nama akun sudah digunakan. Silakan pilih nama akun lain.")
        username = input("Masukkan nama akun baru: ")
    
    with open('Akun Nasabah.txt', 'a') as file:
        file.write(f"{username}: {password}\n")

    print("Akun berhasil dibuat!")
    return True


# =======================
# Fungsi Lihat Barang
# =======================
def lihat_barang():
    with open('database barang.txt', 'r') as file:
        daftar_barang = {}
        for line in file:
            nama_barang, stok, harga = line.strip().split(': ')
            daftar_barang[nama_barang] = {
                'stok': int(stok),
                'harga': int(harga),
            }

    print(f"{'Nama Barang':<15} {'Stok':<8} {'Harga':<10}")
    print("-" * 35)
        
    for nama, detail in daftar_barang.items():
        print(f"{nama.title():<15} {detail['stok']:<8} Rp{detail['harga']:,}")
    return daftar_barang


# ========================
# Fungsi Keranjang Belanja
# ========================
def keranjang(daftar_barang):
    keranjang_belanja = {}
    milih_barang = True
    input_jumlah = True
    
    while milih_barang:
        barang_dibeli = input("\nMasukkan nama barang yang ingin dibeli: ").lower()
            
        if barang_dibeli not in daftar_barang:
            print('Maaf, nama barang tidak tersedia.')
            continue
            
        while True:
            jumlah_barang_dibeli = int(input("\nMasukkan jumlah barang yang ingin dibeli: "))
        
            if jumlah_barang_dibeli <= 0:
                print('Maaf, jumlah barang yang dibeli tidak valid.')
                continue
            elif jumlah_barang_dibeli + keranjang_belanja.get(barang_dibeli, 0) <= daftar_barang[barang_dibeli]['stok']:
                if barang_dibeli in keranjang_belanja:
                    keranjang_belanja[barang_dibeli] += jumlah_barang_dibeli
                else:
                    keranjang_belanja[barang_dibeli] = jumlah_barang_dibeli
                
                break
            else:
                print('Maaf, stok barang tidak mencukupi.')
            
                ubah_jumlah = input("Apakah Anda ingin mengubah jumlah pembelian? (y/n): ").lower()
                
                while ubah_jumlah not in ['y', 'n']:
                    ubah_jumlah = input("Pilihan tidak valid. Apakah Anda ingin mengubah jumlah pembelian? (y/n): ").lower()
                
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


# ========================
# Fungsi Hitung Total
# ========================
def hitung_total(keranjang_belanja, daftar_barang):
    total_harga = 0
    
    for nama, jumlah in keranjang_belanja.items():
        harga_barang = daftar_barang[nama]['harga']
        total_harga += harga_barang * jumlah
    
    print(f"\nTotal harga belanjaan Anda adalah: Rp{total_harga:,}")
    return total_harga


# ========================
# Fungsi Update Stok
# ========================
def update_stok(keranjang_belanja, daftar_barang):
    for nama, jumlah in keranjang_belanja.items():
        daftar_barang[nama]['stok'] -= jumlah

    with open('database barang.txt', 'w') as file:
        for nama, detail in daftar_barang.items():
            file.write(f"{nama}: {detail['stok']}: {detail['harga']}\n")


# ========================
# Fungsi Proses Bayar (Dipakai Bareng E-Wallet & Bank)
# ========================
def proses_bayar(total_harga, nama_layanan, nama_file, jenis_ganti):
    print(f'\nAnda memilih {nama_layanan} sebagai metode pembayaran.')
    with open(nama_file, 'r') as file:
        for line in file:
            data = line.strip().split(': ')
            saldo = int(data[0])
            pin_tersimpan = data[1]

    while True:
        if saldo < total_harga:
            print(f'Saldo {nama_layanan} Anda ({saldo}) tidak mencukupi (total: {total_harga}).')
            pilihan = input(
                f'\n1. Top up saldo {nama_layanan}'
                f'\n2. Ganti {jenis_ganti} lain'
                '\n3. Ganti cara pembayaran'
                '\nPilih (1/2/3): '
            )

            if pilihan == '1':
                jumlah_top_up = int(input('\nMasukkan jumlah top up: '))
                saldo += jumlah_top_up
                with open(nama_file, 'w') as file:
                    file.write(f'{saldo}: {pin_tersimpan}')
                print(f'Saldo {nama_layanan} berhasil ditambahkan. Saldo saat ini: {saldo}')
            elif pilihan == '2':
                return 'ganti'
            elif pilihan == '3':
                return 'metode'
            else:
                print('Pilihan tidak valid. Silakan pilih 1, 2, atau 3.')
        else:
            percobaan = 3
            while percobaan > 0:
                pin_input = input(f'\nMasukkan PIN 6 digit {nama_layanan} untuk konfirmasi: ')
                if len(pin_input) != 6 or not pin_input.isdigit():
                    print('PIN harus berupa 6 digit angka.')
                elif pin_input == pin_tersimpan:
                    saldo_akhir = saldo - total_harga
                    print(f'Pembayaran berhasil! Saldo {nama_layanan} Anda setelah pembayaran: {saldo_akhir}')
                    print('Terimakasih telah berbelanja di supermarket kami!')
                    with open(nama_file, 'w') as file:
                        file.write(f'{saldo_akhir}: {pin_tersimpan}')
                    return 'berhasil'
                else:
                    percobaan -= 1
                    if percobaan > 0:
                        print(f'PIN salah! Sisa percobaan: {percobaan}')
                    else:
                        print('PIN salah 3 kali. Transaksi dibatalkan.')
                        return 'ganti'


# ========================
# Fungsi E-Wallet
# ========================
def e_wallet(total_harga):
    while True:
        print('\nAnda memilih E-Wallet sebagai metode pembayaran.')
        pilihan = input(
            'Pilih E-Wallet yang ingin digunakan:'
            '\n1. OVO'
            '\n2. Gopay'
            '\n3. Dana'
            '\n4. Kembali ke pilihan cara pembayaran'
            '\nPilih (1/2/3/4): '
        )

        if pilihan == '1':
            hasil = proses_bayar(total_harga, 'OVO', 'ovo.txt', 'E-Wallet')
        elif pilihan == '2':
            hasil = proses_bayar(total_harga, 'Gopay', 'gopay.txt', 'E-Wallet')
        elif pilihan == '3':
            hasil = proses_bayar(total_harga, 'Dana', 'dana.txt', 'E-Wallet')
        elif pilihan == '4':
            return False
        else:
            print('Pilihan tidak valid. Silakan pilih 1, 2, 3, atau 4.')
            continue

        if hasil == 'berhasil':
            return True
        elif hasil == 'metode':
            return False


# ========================
# Fungsi Transfer Bank
# ========================
def transfer_bank(total_harga):
    while True:
        print('\nAnda memilih Transfer Bank sebagai metode pembayaran.')
        pilihan = input(
            'Pilih bank yang ingin digunakan:'
            '\n1. BCA'
            '\n2. Mandiri'
            '\n3. BRI'
            '\n4. BNI'
            '\n5. Kembali ke pilihan cara pembayaran'
            '\nPilih (1/2/3/4/5): '
        )

        if pilihan == '1':
            hasil = proses_bayar(total_harga, 'BCA', 'bca.txt', 'bank')
        elif pilihan == '2':
            hasil = proses_bayar(total_harga, 'Mandiri', 'mandiri.txt', 'bank')
        elif pilihan == '3':
            hasil = proses_bayar(total_harga, 'BRI', 'bri.txt', 'bank')
        elif pilihan == '4':
            hasil = proses_bayar(total_harga, 'BNI', 'bni.txt', 'bank')
        elif pilihan == '5':
            return False
        else:
            print('Pilihan tidak valid. Silakan pilih 1, 2, 3, 4, atau 5.')
            continue

        if hasil == 'berhasil':
            return True
        elif hasil == 'metode':
            return False


# ========================
# Fungsi Pembayaran
# ========================
def pembayaran(total_harga):
    while True:
        cara_bayar = input(
            '\nMasukkan cara pembayaran: '
            '\nA. E-Wallet'
            '\nB. Transfer Bank'
            '\nPilih salah satu (A/B): '
        ).lower()

        if cara_bayar == 'a':
            if e_wallet(total_harga):
                return
        elif cara_bayar == 'b':
            if transfer_bank(total_harga):
                return
        else:
            print('Pilihan tidak valid. Silakan pilih A atau B.')


# ========================
# Fungsi Halaman Utama
# ========================
def halaman_utama():
    print("\nSelamat datang di aplikasi supermarket!")
    
    daftar_barang = lihat_barang()
    keranjang_belanja = keranjang(daftar_barang)
    total_harga = hitung_total(keranjang_belanja, daftar_barang)
    update_stok(keranjang_belanja, daftar_barang)
    pembayaran(total_harga)


# =======================
# Fungsi Main
# =======================
def main():
    punya_akun = akses_akun()
    if punya_akun:
        halaman_utama()

if __name__ == "__main__":
    main()