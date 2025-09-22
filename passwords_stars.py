password = input("New Password: ")

while len(password) < 8:
    print ("Invalid Password Length")
    password = input("New Password: ")
print ("Password is set: " + "*"*len(password))

