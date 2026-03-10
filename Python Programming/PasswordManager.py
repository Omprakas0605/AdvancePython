class PasswordManager:

    passwords = []

    def encrypt(self, text):
        result = ""
        for i in text:
            result = result + chr(ord(i) + 3)
        return result

    def decrypt(self, text):
        result = ""
        for i in text:
            result = result + chr(ord(i) - 3)
        return result

    def add_password(self):
        pwd = input("Enter password: ")
        PasswordManager.passwords.append(self.encrypt(pwd))
        print("Password stored")

    def view_passwords(self):
        if len(PasswordManager.passwords) == 0:
            print("No passwords stored")
        else:
            for p in PasswordManager.passwords:
                print("Password:", self.decrypt(p))

    def edit_password(self):
        old = input("Enter old password: ")
        enc_old = self.encrypt(old)

        if enc_old in PasswordManager.passwords:
            new = input("Enter new password: ")
            index=PasswordManager.passwords.index(enc_old)
            PasswordManager.passwords[index] = self.encrypt(new)
            print("Password updated")
        else:
            print("Password not found")
pm=PasswordManager()
while True:
    print("\n1.Add Password")
    print("2.View Passwords")
    print("3.Edit Password")
    print("4.Exit")
    ch=input("Enter choice: ")
    if ch=="1":
        pm.add_password()
    elif ch=="2":
        pm.view_passwords()
    elif ch=="3":
        pm.edit_password()
    elif ch=="4":
        break
    else:
        print("Invalid choice")