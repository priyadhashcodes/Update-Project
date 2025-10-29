from tkinter import *
from tkinter import messagebox

def check():
  messagebox.showinfo("message")

def clear():
   Textbox.delete(0,END)




window=Tk()
window.geometry("500x500")
window.title("Priya")

c1=IntVar()
c2=IntVar()
c3=IntVar()

lab=Button(window,text="Submit",font=("times",13),fg="Green")
lab.pack(fill="x")


Textbox=Entry(window,text="Developer",bg="Pink",fg="Black",show="****")
Textbox.pack()

btn=Button(window,text="Reset")
btn.pack()
SubBtn=Button(window,text="Clear",command=clear,fg="Orange")
SubBtn.pack(fill="x")


chCb=Checkbutton(window,text="Sai",variable=c1,onvalue=1,offvalue=0,command=check)
chCb.pack()
chCb1=Checkbutton(window,text="Kowsi",variable=c2,onvalue=1,offvalue=0)
chCb1.pack()
window.mainloop()


