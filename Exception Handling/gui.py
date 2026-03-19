from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox

root = Tk()
root.title("Student Form")
root.iconbitmap("pixel2.ico")

root.geometry('500x500+0+0')
root.configure(background='#00704A')

# login function
def login():
    email = email_entry.get()
    password = password_entry.get()

    # simple login validation
    if email == "om@gmail.com" and password == "om2005":
        messagebox.showinfo("Login", "Login Successful")
    elif email == "" or password == "":
        messagebox.showwarning("Error", "Please enter Email and Password")
    else:
        messagebox.showerror("Login Failed", "Invalid Email or Password")


# image
img = Image.open('star.png')
resize_img = img.resize((100,70))
img = ImageTk.PhotoImage(resize_img)

img_label = Label(root,image=img)
img_label.pack(pady=10,padx=20)

# text label
text_label = Label(root,text="Giet Bucks",font=('Arial',18,'bold'),bg='#00704A',fg='white')
text_label.pack(pady=10,padx=20)

email_label = Label(root,text="Email",font=('Arial',18,'bold'),bg='#00704A',fg='white')
email_label.pack(pady=(20,5))

email_entry = Entry(root,font=('Arial',18,'bold'),fg='black',bg='white')
email_entry.pack(pady=(5,10))

password_label = Label(root,text="Password",font=('Arial',18,'bold'),bg='#00704A',fg='white')
password_label.pack(pady=(20,5))

password_entry = Entry(root,font=('Arial',18,'bold'),fg='black',bg='white', show="*")
password_entry.pack(pady=(5,10))

login_btn = Button(root,text="Login",font=('Arial',18,'bold'),bg='#00704A',fg='white', command=login)
login_btn.pack(pady=(5,10))

register_label = Label(root,text="Don't have an account?",font=('Arial',12),bg='#00704A',fg='white')
register_label.pack(pady=(20,5))

root.mainloop()