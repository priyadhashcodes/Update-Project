from tkinter import *
from tkinter import messagebox

def Submit():
    if(c1.get()==1):
       val=c1.get()
       messagebox.showinfo("Message",val)

    elif(c2.get() == 0):
        val = c2.get()
        messagebox.showinfo("Mess",val)
    elif (c3.get() == 1):
        val= c3.get()
        messagebox.showinfo("Mess", val)

def clear():
  messagebox.showinfo()

window=Tk()

window.geometry("500x500")
window.title("Check Button")

c1=IntVar()
c2=IntVar()
c3=IntVar()

lbl=Label(window,text="Check Button",bg="#2c3e50",fg="White",padx=30,pady=10,font=("times",20,"bold"))
lbl.pack(fill=X)


chk1=Checkbutton(window,text="VB.Net",variable=c1,onvalue=1,offvalue=0)
chk2=Checkbutton(window,text="C#.Net",variable=c2,onvalue=1,offvalue=0)
chk3=Checkbutton(window,text="Asp.Net",variable=c3,onvalue=1,offvalue=0)


chk1.pack()
chk2.pack()
chk3.pack()


sub=Button(window,text="Submit",bg="Green",fg="white",pady=10,padx=30,width=5,font=("times",15,"bold"),command=Submit)
sub.pack()

clr=Button(window,text="Clear",bg="red",fg="white",pady=10,padx=30,width=5,font=("times",15,"bold"),command=clear)
clr.pack()

window.mainloop()