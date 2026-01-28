# Belajar list

pair = ["xau/usd", "usd/chf", "usd/jpy", "usd/jpy"]
print(pair)

pair.append("oil/usd")
pair.append("usd/idr")
print(pair)
print(pair[0]) #index list / array dimulai dari 1

pair.remove("xau/usd") # udah banyak yag stress karena ini. mending dihapus aja.
print(pair)
print(pair[4])

