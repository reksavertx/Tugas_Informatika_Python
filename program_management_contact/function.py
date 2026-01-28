# Program Management Contact

def lihat_contact(daftar_contact):
    for contact in daftar_contact:
        print("="*20)
        print(f"Nama : {contact['nama']}")
        print(f"Email : {contact['email']}")
        print(f"Nomer Telepon : {contact['no_telp']}")


def tambah_contact():
    nama  = input("Masukkan Nama Kamu : ")
    email = input("Masukkan Email Kmau : ")
    no_telp = input("Masukkan Nomor Telepon kamu : ")
    contact = {
        "nama":nama,
        "email":email,
        "no_telp":no_telp
    }
    return contact

def hapus_contact(daftar_contact):
    telepon_del = input("Inputkan nomer telepon data yang ingin anda hapus : ")
    
    index = -1

    for i in range(0, len(daftar_contact)):
        contact = daftar_contact[i]
        if telepon_del == contact['no_telp']: 
            index = i
            break
    
    if index == -1:
        print("Data Nomor telepon tidak ditemukan !!!")
    else:
        del daftar_contact[index]
        print("Berhasil menghapus data contact")

def cari_contact(daftar_contact):
    nama_yang_dicari = input("Nama yang ingin anda cari : ")

    for contact in daftar_contact:
        nama = contact["nama"]
        if nama.lower().find(nama_yang_dicari.lower()) != -1 :
            print("="*20)
            print(f"Nama : {contact['nama']}")
            print(f"Email : {contact['email']}")
            print(f"Nomer Telepon : {contact['no_telp']}")