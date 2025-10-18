import random

a = '+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890'
len_pass = int(input('Введите длинну пароля'))
password = ''

for i in range(len_pass):
    password += random.choice(a)

print(password)