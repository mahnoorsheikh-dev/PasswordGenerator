import random
import string

pass_val = 8
char_val = string.ascii_letters + string.digits + string.punctuation

Password = "".join([random.choice(char_val) for i in range(pass_val)])

print("Your Random Generated Password is : ", Password)