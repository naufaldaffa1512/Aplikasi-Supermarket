# keranjang_belanja = {}
# milih_barang = True
# input_jumlah = True

# daftar_barang = {
#             'mie goreng': {
#                 'stok': 30,
#                 'harga': 4000
#             },
#             'garam': {
#                 'stok': 50,
#                 'harga': 3000
#             },
#             'telor': {
#                 'stok': 80,
#                 'harga': 27000
#             }
#         }


# while milih_barang:
#     barang_dibeli = input("\nMasukkan nama barang yang ingin dibeli: ").lower()
            
#     if barang_dibeli not in daftar_barang:
#         print('Maaf, nama barang tidak tersedia.')
#         continue
    
#     while input_jumlah:
#         jumlah_barang_dibeli = int(input("\nMasukkan jumlah barang yang ingin dibeli: "))
        
#         if jumlah_barang_dibeli <= 0:
#             print('Maaf, jumlah barang yang dibeli tidak valid.')
#             continue
#         elif jumlah_barang_dibeli <= daftar_barang[barang_dibeli]['stok']:
#             if barang_dibeli in keranjang_belanja:
#                 keranjang_belanja[barang_dibeli] += jumlah_barang_dibeli
#             else:
#                 keranjang_belanja[barang_dibeli] = jumlah_barang_dibeli
            
#             daftar_barang[barang_dibeli]['stok'] -= jumlah_barang_dibeli
#             input_jumlah = False
#         else:
#             print('Maaf, stok barang tidak mencukupi.')
            
#             ubah_jumlah = input("Apakah Anda ingin mengubah jumlah pembelian? (y/n): ").lower()
#             if ubah_jumlah == 'y':
#                 continue
#             else:
#                 break
        
#     for nama, detail in keranjang_belanja.items(): #Nampilin isi keranjang belanja
#         print(f"{nama.title()}: {detail}")
        
#     milih_lagi = input("\nApakah Anda ingin membeli barang lain? (y/n): ").lower()
#     if milih_lagi != 'y':
#         milih_barang = False
        
# with open('keranjang_belanja.txt', 'w') as file:
#     for nama, jumlah in keranjang_belanja.items():
#         file.write(f"{nama.title()}: {jumlah}\n")


with open('Akun Nasabah.txt', 'r') as file:
    for line in file:
        nama_akun, password_akun = line.strip().split(': ')
        print(f"{nama_akun}: {password_akun}")