# Belajar Set

# list ---> []
# tuple ----> ()
# set -----> {}

warga = {"budi","eka","rani","rano","ani"}
print(warga)

warga.add("beno")
print(warga)


# set gak bisa menambahkan data yang sama

warga.add("beno")
warga.add("beno")
print(warga)

# set gak bisa di index seperti list, tetapi tetap bisa menambah atau mengurangi
warga.add("toni")
print(warga)
warga.remove("eka")
print(warga)

# fyi ternyata data set urut yaa, dari huruf terbesar ke terkecil

# ini hasil ouputnya
#{'rano', 'rani', 'eka', 'budi', 'ani'}
#{'rano', 'rani', 'eka', 'beno', 'budi', 'ani'}
#{'rano', 'rani', 'eka', 'beno', 'budi', 'ani'}
#{'rano', 'toni', 'rani', 'eka', 'beno', 'budi', 'ani'}
#{'rano', 'toni', 'rani', 'beno', 'budi', 'ani'}
