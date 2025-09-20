
from tkinter import *
import tkinter as tk

#GUI
window = tk.Tk()
window.geometry("600x300")
window.title("Guessing the Number")
window.grid()

#Main Title
ProgName = Label(window,text='Guess the Number',font=("Museo 900",20),fg="black")
ProgName.place(relx=0.5,rely=0.1,anchor="center")


#display box
resultbox = Label(window,font=('Poppins',20),width=25,height=2,borderwidth=2,relief="solid")
resultbox.place(relx=0.5,rely=0.8, anchor= "center")

window.mainloop()


"""
#def Range():
i=0
j=int(input("Enter the Highest Range Value: "))
range={i,j}
print(range)
"""

