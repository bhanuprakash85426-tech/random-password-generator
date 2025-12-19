import random
import string
pass_len = 8
password = " "
char_values = string.ascii_letters+string.digits+string.punctuation
for i in range(pass_len):
    password = password+random.choice(char_values)
print("Random password:",password)