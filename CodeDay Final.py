import random
import pickle
import os

# Password generator function
def passwordGen(length):
    lower = "abcdefghijklmnopqrstuvwxyz"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    num = "1234567890"
    special = "@_."

    all_chars = lower + upper + num + special
    password = "".join(random.sample(all_chars, length))
    print(f"Password: {password} \n")
    return password

# Adding a new password
def addPass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    with open(file_path, "ab") as file:
        domain = input("Enter domain name (Example: google.com): ").lower().strip()
        email = input("Enter the Username/ E-Mail Used: ").lower().strip()
        query = int(input("1. Enter your own password \n2. Generate a strong password\n----> "))

        if query == 1:
            password = input("Enter the password: ")
            row = [domain, email, lorem(password)]
            pickle.dump(row, file)
        elif query == 2:
            while True:
                length = int(input("Enter length for the password (For stronger passwords, length must be more than 8): "))
                password = passwordGen(length)
                keep = input("Keep the given password? (y/n): ").strip().lower()
                if keep == "y":
                    row = [domain, email, lorem(password)]
                    pickle.dump(row, file)
                    break

# Edit existing password
def editPass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    found = False
    with open(file_path, "rb+") as file:
        domain = input("Enter domain name: ").lower().strip()
        email = input("Enter the Username/ E-Mail Used: ").lower().strip()

        while True:
            cpos = file.tell()
            try:
                rec = pickle.load(file)
                if rec[0] == domain and rec[1] == email:
                    password = input("Enter the updated password: ")
                    rec[2] = lorem(password)
                    file.seek(cpos)
                    pickle.dump(rec, file)
                    found = True
            except EOFError:
                if not found:
                    print("Record not found. Please check the information.")
                break

# Remove a password
def removePass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    temp_file_path = os.path.join(os.getcwd(), "TempPasswords.dat")

    with open(file_path, "rb") as ifile, open(temp_file_path, "wb") as ofile:
        domain = input("Enter domain name: ").lower().strip()
        email = input("Enter the Username/ E-Mail Used: ").lower().strip()

        while True:
            try:
                rec = pickle.load(ifile)
                if rec[0] != domain or rec[1] != email:
                    pickle.dump(rec, ofile)
            except EOFError:
                break

    os.remove(file_path)
    os.rename(temp_file_path, file_path)

# Display all passwords
def displayAllPass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    with open(file_path, "rb") as file:
        try:
            while True:
                rec = pickle.load(file)
                print(f"Domain: {rec[0]}, Email: {rec[1]}, Password: {translate(rec[2])}")
        except EOFError:
            pass

# Display a specific password
def displayPass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    domain = input("Enter domain name: ").lower().strip()
    email = input("Enter the Username/ E-Mail Used: ").lower().strip()

    with open(file_path, "rb") as file:
        while True:
            try:
                rec = pickle.load(file)
                if rec[0] == domain and rec[1] == email:
                    print(f"Password: {translate(rec[2])}")
            except EOFError:
                break

# Convert password to Lorem Ipsum
def lorem(password):
    new_pass = []
    for i in password:
        if i == 'A': new_pass.append('Lorem')
        elif i == 'a': new_pass.append('ipsum')
        elif i == 'B': new_pass.append('dolor')
        elif i == 'b': new_pass.append('sit')
        elif i == 'C': new_pass.append('amet')
        elif i == 'c': new_pass.append('consectetur')
        elif i == 'D': new_pass.append('adipiscing')
        elif i == 'd': new_pass.append('elit')
        elif i == 'E': new_pass.append('In')
        elif i == 'e': new_pass.append('lobortis')
        elif i == 'F': new_pass.append('metus')
        elif i == 'f': new_pass.append('ac')
        elif i == 'G': new_pass.append('sodales')
        elif i == 'g': new_pass.append('pulvinar')
        elif i == 'H': new_pass.append('mauris')
        elif i == 'h': new_pass.append('setertits')
        elif i == 'I': new_pass.append('massa')
        elif i == 'i': new_pass.append('vitae')
        elif i == 'J': new_pass.append('ultricies')
        elif i == 'j': new_pass.append('libero')
        elif i == 'K': new_pass.append('neque')
        elif i == 'k': new_pass.append('ac')
        elif i == 'L': new_pass.append('tortor')
        elif i == 'l': new_pass.append('Vestibulum')
        elif i == 'M': new_pass.append('iaculis')
        elif i == 'm': new_pass.append('defrant')
        elif i == 'N': new_pass.append('ab')
        elif i == 'n': new_pass.append('posuere')
        elif i == 'O': new_pass.append('blandit')
        elif i == 'o': new_pass.append('purus')
        elif i == 'P': new_pass.append('leo')
        elif i == 'p': new_pass.append('accumsan')
        elif i == 'Q': new_pass.append('lacus')
        elif i == 'q': new_pass.append('quis')
        elif i == 'R': new_pass.append('feugiat')
        elif i == 'r': new_pass.append('trumala')
        elif i == 'S': new_pass.append('mi')
        elif i == 's': new_pass.append('eget')
        elif i == 'T': new_pass.append('adipiscing')
        elif i == 't': new_pass.append('elit')
        elif i == 'U': new_pass.append('Ut')
        elif i == 'u': new_pass.append('quam')
        elif i == 'V': new_pass.append('vel')
        elif i == 'v': new_pass.append('convallis')
        elif i == 'W': new_pass.append('interdum')
        elif i == 'w': new_pass.append('Aliquam')
        elif i == 'X': new_pass.append('faucibus')
        elif i == 'x': new_pass.append('arcu')
        elif i == 'Y': new_pass.append('blandit')
        elif i == 'y': new_pass.append('pretium')
        elif i == 'Z': new_pass.append('pharetra')
        elif i == 'z': new_pass.append('Sed')
        elif i == '1': new_pass.append('lacinia')
        elif i == '2': new_pass.append('gravida')
        elif i == '3': new_pass.append('philtrum')
        elif i == '4': new_pass.append('joebsub')
        elif i == '5': new_pass.append('maknae')
        elif i == '6': new_pass.append('Selide')
        elif i == '7': new_pass.append('filtump')
        elif i == '8': new_pass.append('jklit')
        elif i == '9': new_pass.append('dbosek')
        elif i == '0': new_pass.append('lkoss')
        elif i == '@': new_pass.append('dignissim')
        elif i == '_': new_pass.append('Maecenas')
        elif i == '.': new_pass.append('turpis')
    return new_pass

# Translate back to original password
def translate(password):
    old_pass = []
    for i in password:
        if i == 'Lorem': old_pass.append('A')
        elif i == 'ipsum': old_pass.append('a')
        elif i == 'dolor': old_pass.append('B')
        elif i == 'sit': old_pass.append('b')
        elif i == 'amet': old_pass.append('C')
        elif i == 'consectetur': old_pass.append('c')
        elif i == 'adipiscing': old_pass.append('D')
        elif i == 'elit': old_pass.append('d')
        elif i == 'In': old_pass.append('E')
        elif i == 'lobortis': old_pass.append('e')
        elif i == 'metus': old_pass.append('F')
        elif i == 'ac': old_pass.append('f')
        elif i == 'sodales': old_pass.append('G')
        elif i == 'pulvinar': old_pass.append('g')
        elif i == 'mauris': old_pass.append('H')
        elif i == 'setertits': old_pass.append('h')
        elif i == 'massa': old_pass.append('I')
        elif i == 'vitae': old_pass.append('i')
        elif i == 'ultricies': old_pass.append('J')
        elif i == 'libero': old_pass.append('j')
        elif i == 'neque': old_pass.append('K')
        elif i == 'ac': old_pass.append('k')
        elif i == 'tortor': old_pass.append('L')
        elif i == 'Vestibulum': old_pass.append('l')
        elif i == 'iaculis': old_pass.append('M')
        elif i == 'defrant': old_pass.append('m')
        elif i == 'ab': old_pass.append('N')
        elif i == 'posuere': old_pass.append('n')
        elif i == 'blandit': old_pass.append('O')
        elif i == 'purus': old_pass.append('o')
        elif i == 'leo': old_pass.append('P')
        elif i == 'accumsan': old_pass.append('p')
        elif i == 'lacus': old_pass.append('Q')
        elif i == 'quis': old_pass.append('q')
        elif i == 'feugiat': old_pass.append('R')
        elif i == 'trumala': old_pass.append('r')
        elif i == 'mi': old_pass.append('S')
        elif i == 'eget': old_pass.append('s')
        elif i == 'adipiscing': old_pass.append('T')
        elif i == 'elit': old_pass.append('t')
        elif i == 'Ut': old_pass.append('U')
        elif i == 'quam': old_pass.append('u')
        elif i == 'vel': old_pass.append('V')
        elif i == 'convallis': old_pass.append('v')
        elif i == 'interdum': old_pass.append('W')
        elif i == 'Aliquam': old_pass.append('w')
        elif i == 'faucibus': old_pass.append('X')
        elif i == 'arcu': old_pass.append('x')
        elif i == 'blandit': old_pass.append('Y')
        elif i == 'pretium': old_pass.append('y')
        elif i == 'pharetra': old_pass.append('Z')
        elif i == 'Sed': old_pass.append('z')
        elif i == 'lacinia': old_pass.append('1')
        elif i == 'gravida': old_pass.append('2')
        elif i == 'philtrum': old_pass.append('3')
        elif i == 'joebsub': old_pass.append('4')
        elif i == 'maknae': old_pass.append('5')
        elif i == 'Selide': old_pass.append('6')
        elif i == 'filtump': old_pass.append('7')
        elif i == 'jklit': old_pass.append('8')
        elif i == 'dbosek': old_pass.append('9')
        elif i == 'lkoss': old_pass.append('0')
        elif i == 'dignissim': old_pass.append('@')
        elif i == 'Maecenas': old_pass.append('_')
        elif i == 'turpis': old_pass.append('.')
    return ''.join(old_pass)

# Check the strength of a password
def strengthPass():
    file_path = os.path.join(os.getcwd(), "/Users/trinabhmarwah/Desktop/Programming/Python/Board Project/Passwords.dat")
    domain = input("Enter domain name: ").lower().strip()
    email = input("Enter the Username/ E-Mail Used: ").lower().strip()
    score = 0

    with open(file_path, "rb") as file:
        while True:
            try:
                rec = pickle.load(file)
                if rec[0] == domain and rec[1] == email:
                    password = translate(rec[2])
                    if any(c.isupper() for c in password): score += 1
                    if any(c.islower() for c in password): score += 1
                    if any(c.isdigit() for c in password): score += 1
                    if any(c in "@_." for c in password): score += 2
            except EOFError:
                break

    if score == 5:
        print("Very Strong")
    elif 3 <= score < 5:
        print("Moderately Strong")
    else:
        print("Weak")

# Main program
xpass = "codeday"
print("Welcome to X.Crypt")
count = 0

while count < 5:
    userAuth = input("Enter your X.Crypt password: ").strip()
    if userAuth != xpass:
        count += 1
        print("Incorrect X.Crypt password!")
    else:
        print("Authentication Successful!")
        break
if count == 5:
    print("Authentication Failed!")
    exit()

print("MENU")
print("\t1. Add a new password")
print("\t2. Update password")
print("\t3. Remove a password")
print("\t4. Display all passwords")
print("\t5. Find password")
print("\t6. Check the strength of a password")
choice = int(input("Enter choice: "))

if choice == 1:
    addPass()
elif choice == 2:
    editPass()
elif choice == 3:
    removePass()
elif choice == 4:
    displayAllPass()
elif choice == 5:
    displayPass()
elif choice == 6:
    strengthPass()