from tkinter import *
from tkinter.font import Font

from tkinter import messagebox

def submit():
     messagebox.showinfo("Message","Submit Button Clicked")
def clear():
    messagebox.showinfo("Message", "Clear Button Clicked")



window=Tk()
window.geometry("500x500")
window.title("Tkinter Butter Widget")
window.config(bg="Pink")
myfont=Font(family="times",size=15,weight="bold")
sub=Button(window,text="Submit",bg="Green",fg="White",padx="30",pady="10",width=10,font="myfont",activebackground="#009432",activeforeground="Yellow",command=submit)
sub.pack(fill=BOTH,expand="True")
clr=Button(window,text="Clear",bg="Red",fg="White",padx="30",pady="10",width=10,font="myfont",activebackground="#ff3838",activeforeground="Yellow",command=clear)
clr.pack(fill=BOTH,expand="True")
window.mainloop()