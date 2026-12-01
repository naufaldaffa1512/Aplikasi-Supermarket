def login():
    akun_customer ={
    "dapul123": "password123",
    "leon s. kurniawan": "hateumbrella123"
    }

    kesempatan_login = 2
    percobaan_login = 0

    while percobaan_login <= kesempatan_login:
        input_login = input('\nMasukkan nama akun anda: ')
        input_password = input('Masukkan password: ')
    
        if input_login not in akun_customer:
            print('Maaf, nama akun tidak ditemukan.')
            percobaan_login += 1
    
        else:
            if input_password != akun_customer[input_login]:
                print('Maaf, password salah.')
                percobaan_login += 1
        
            else: 
                return True

    else:
        print('\nMaaf, percobaan login anda habis.')
        return False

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

def keranjang():
    keranjang_belanja = []
    

def halaman_utama():
    print("\nSelamat datang di aplikasi supermarket!")
    
    lihat_barang()
    




def main():
    if login():
        halaman_utama()


if __name__ == "__main__":
    main()
