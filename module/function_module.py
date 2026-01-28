# membuat function yang akan diimport di module.py

def tambah(*angka):
    hasil = 0
    for i in angka:
        hasil+=i
    return hasil

def say_hai(nama):
    return f"Hai {nama}, apa kabar hari ini ?"