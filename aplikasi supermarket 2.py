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
# Fungsi Pembayaran
# ========================
def e_wallet(total_harga):
    print('Anda memilih E-Wallet sebagai metode pembayaran.\n')
    with open('e-wallet.txt', 'r') as file:
        for line in file: 
            saldo = int(line)
        
    saldo_akhir = saldo - total_harga
    
    print(f'Saldo E-Wallet Anda setelah pembayaran: {saldo_akhir}')
    print('Terimakasih telah berbelanja di supermarket kami!')
    with open('e-wallet.txt', 'w') as file:
        file.write(f'{saldo_akhir}')


# ========================
# Fungsi Transfer Bank
# ========================
def transfer_bank(total_harga):
    print('Anda memilih Transfer Bank sebagai metode pembayaran.')
    with open('bank.txt', 'r') as file:
        for line in file:
            saldo = int(line)
        print(f'Saldo bank anda: {saldo}')


# ========================
# Fungsi Pembayaran
# ========================
def pembayaran(total_harga):
    while True:
        cara_bayar = input(
            'Masukkan cara pembayaran: '
            '\nA. E-Wallet\n'
            'B. Transfer Bank\n'
            'C. COD (Cash on Delivery)\n'
            '\nPilih salah satu (A/B/C): '
        ).lower()

        if cara_bayar == 'a':
            with open('e-wallet.txt', 'r') as file:
                for line in file:
                    saldo = int(line)

            while True:
                if saldo < total_harga:
                    print('Saldo E-Wallet Anda tidak mencukupi untuk melakukan pembayaran.')
                    pilihan = input(
                        '\n1. Top up saldo\n'
                        '2. Ganti cara pembayaran\n'
                        'Pilih (1/2): '
                    )

                    if pilihan == '1':
                        jumlah_top_up = int(input('\nMasukkan jumlah top up: '))
                        saldo += jumlah_top_up
                        with open('e-wallet.txt', 'w') as file:
                            file.write(f'{saldo}')
                        print(f'Saldo E-Wallet Anda berhasil ditambahkan. Saldo saat ini: {saldo}')
                    elif pilihan == '2':
                        break
                    else:
                        print('Pilihan tidak valid. Silakan pilih 1 atau 2.')
                else:
                    e_wallet(total_harga)
                    return
        elif cara_bayar == 'b':
            transfer_bank(total_harga)
            return
        else:
            print('Pilihan tidak valid. Silakan pilih A, B, atau C.')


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