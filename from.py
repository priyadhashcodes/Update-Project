from tkinter import *
from tkinter.font import Font

from Label import myfont

window=Tk()
window.geometry("500x500")
window.title("Priya Dashboard")
window.config(bg="#DFFF00")
window.resizable(height="false",width="false")
myfont=Font(family="times",size=20,weight="bold",slant="italic",underline=1,overstrike=1)
lab=Label(window,font=myfont,text="Welcome To Tkinter",bg="#0a3d62",fg="white",padx=10,pady=10,relief="raised")
lab.pack()
myfont1=Font(family="times",size=25,weight="bold")
lab1=Label(window,font=myfont1,text="Welcome To Tkinter",bg="#0a3d62",fg="Red",padx=10,pady=10,relief="raised")
lab1.pack()
window.mainloop()


