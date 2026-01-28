# Program Management Contact
import function as fc

# List of dictionary
daftar_contact = []

# Menu program
while True:
    print("""
    #MENU
    1. Daftar contact
    2. Tambah contact
    3. Hapus contact
    4. Cari contact
    0. exit
    """)

    menu  = input("Masukkan pilihan yang anda butuhkan : ")
    if menu == "0":
        print("Program selesai")
        break
    elif menu == "1":
        fc.lihat_contact(daftar_contact)
    elif menu == "2":
        contact = fc.tambah_contact()
        daftar_contact.append(contact)
    elif menu == "3":
        fc.hapus_contact(daftar_contact)
    elif menu == "4":
        fc.cari_contact(daftar_contact)
    else:
        print("Menu tidak tersedia ")
    