#password
import random
symbol = ("@","#","!","$","&","*")
alphabet = ("a","b","c","p","q","r","s","k")
num = ("2","3","4","9")
p = int(input("what you want to choose? @,#,!,$,&,* : "))
b = int(input("What you want? a,b,c,p,q,r,s,k : "))
n = int(input("What number you want to choose? 2,3,4,9 : "))
password = []
for char in range (1, p+1):
    password += random.choice(symbol)
for char in range (1,b+1 ):
    password += random.choice(alphabet)
for char in range (1, n+1 ):
    password += random.choice(num)
#print(password)
random.shuffle(password)
#print(password)
final_password = ""
for char in password:
    final_password += char
print(f"the final password of yours is : {final_password }")

