#elif statement

pertanyaan = input("""
PILIH OPSI YANG BENAR !!!!
Ikan bernafas dengan
a. air
b. insan
c. oksigen
d. izin allah

Jawaban  : """)

pertanyaan = pertanyaan.lower() # agar A = a
if (pertanyaan == "d"):
    print("yeay kamu benar")
elif (pertanyaan == "a" or pertanyaan == "d" or pertanyaan == "c"):
    print("Sepertniya kamu kurang tepat")
else:
    print("opsinya cuma dari a - d eeuuuyyyyyy")