import random
letters = ("a", "A", "b", "B", "c", "C", "d", "D", "e", "E", "f", "F", "g", "G", "h",
           "H", "i", "I", "j", "J", "k", "K", "l", "L", "m", "M", "n", "N", "o",
           "O","p", "P", "q", "Q", "r", "R", "s", "S", "t", "T", "u", "U", "v",
           "V", "w", "W", "x", "X", "y", "Y", "z", "Z")
numbers= ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")
symbols=("!",  "#", "$", "%", "&", "'", "(", ")", "*", "+", ",", "-", ".", "/",
         ":", ";", "<", "=", ">", "?", "@", "[",  "]", "^", "_", "`", "{",
         "|", "}", "~")
print ("welcome to password generator")
n_letters = int(input("how many letters you want to generate?/n : "))
n_symbols = int(input("how many symbols you want to generate?/n : "))
n_numbers = int(input("how many numbers you want to generate?/n : "))
password = ''
for i in range(n_letters+1):
    password += random.choice(letters)
for i in range(n_symbols+1):
    password += random.choice(symbols)
for i in range(n_numbers+1):
    password += random.choice(numbers)
print (password)
