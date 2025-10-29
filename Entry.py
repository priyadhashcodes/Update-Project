from tkinter import *
#from tkinter.font import Font
from tkinter import messagebox

def getdata():
    data=txtName.get()
    messagebox.showinfo("Message",data)
def clear():
    txtName.delete(0,END)


window=Tk()
window.title("Entry")
window.geometry("500x500")
lab=Label(window,text="Dta")
lab.pack()
txtName=Entry(window,width=30,font=("times",20),selectbackground="black",selectforeground="Yellow")
txtName.pack()
Stn=Button(window,text="Submit",font=("times",15),width=10,padx=30,pady=10,bg="green",fg="white",command=getdata)
Stn.pack()
clr=Button(window,text="Clear",font=("times",15),width=10,padx=30,pady=10,bg="red",fg="white",command=clear)
clr.pack()
window.mainloop()