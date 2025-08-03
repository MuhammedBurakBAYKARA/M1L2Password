import random
chars = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

pass_length = int(input("Şifre uzunluğu ne kadar olsun?"))

random_pass = ""

for i in range(pass_length):
    random_pass += random.choice(chars)

print(random_pass)
