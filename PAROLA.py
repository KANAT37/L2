import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
uzunluk = int(input("parolanın uzunluğu kaç karakter olsun (sadece sayı girin)"))
parola= ""

for i in range(uzunluk):
    parola += random.choice(karakterler)
print(parola)
