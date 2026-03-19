class ContactBook:
    def __init__(self):
        self.contacts={}
    def add(self,name,phone):
        try:
            if name=="" or phone=="":
                raise Exception("Empty fields")
            if name in self.contacts:
                raise Exception("Duplicate entry")
            if not phone.isdigit() or len(phone)!=10:
                raise Exception("Wrong phone format")
            self.contacts[name]=phone
            print("Saved")
        except Exception as e:
            print(e)
    def edit(self,name,phone):
        try:
            if name not in self.contacts:
                raise Exception("Contact not found")
            if not phone.isdigit() or len(phone)!=10:
                raise Exception("Wrong phone format")
            self.contacts[name]=phone
            print("Updated")
        except Exception as e:
            print(e)
    def search(self,name):
        try:
            if name not in self.contacts:
                raise Exception("Contact not found")
            print(name,self.contacts[name])
        except Exception as e:
            print(e)
b=ContactBook()
while True:
    c=input("1.Add 2.Edit 3.Search 4.Exit:")
    if c=="1":
        n=input("Name:")
        p=input("Phone:")
        b.add(n,p)
    elif c=="2":
        n=input("Name:")
        p=input("Phone:")
        b.edit(n,p)
    elif c=="3":
        n=input("Name:")
        b.search(n)
    elif c=="4":
        break