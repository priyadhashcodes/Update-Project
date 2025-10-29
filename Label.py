from tkinter import *
from tkinter.font import Font

window=Tk()
window.geometry("500x300")
window.config(bg="#643939")
window.title("Label")
window.resizable(height="false",width="false")
myfont=Font(family="times",size=20,weight="bold",slant="italic",underline=1,overstrike=1)
lab=Label(window,text="Welcome To Tkinter",font=myfont,bg="#0a3d62",fg="white",padx=40,pady=20,relief="raised")
lab.pack()
myfont1=Font(family="times",size=25,weight="bold")
lab1=Label(window,text="Welcome To Tkinter",font=myfont1,bg="#0a3d62",fg="yellow",padx=40,pady=20,relief="raised")
lab1.pack()
window.mainloop()


'''from tkinter import *

master = Tk()
Label(master, text='First Name').grid(row=0)
Label(master, text='Last Name').grid(row=1)
e1 = Entry(master)
e2 = Entry(master)
e1.grid(row=0, column=1)
e2.grid(row=1, column=1)
mainloop()'''








