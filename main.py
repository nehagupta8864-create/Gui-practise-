#  16
from tkinter import *

win= Tk()
win.title("WsCube Tech")
win.config(bg="Yellow")

lab= Label(win,text="WsCube", font="Arial 30 bold",bg="yellow",fg="black",relief=SUNKEN)
lab.pack(padx=20,pady=20,side="left")
lab1= Label(win, text="tech", font="Arial 30 bold", bg="yellow",fg="black",relief=SUNKEN)
lab1.pack(padx=20,pady=20,side="left")

win.mainloop()

# # 1 Very Basic Window

# from tkinter import *

# win= Tk()
# win.title("**** WsCube Tech ****")
# win.geometry("500x500") # ("WidthxHeight")
# win.minsize(200,200)  # (width,height)
# win.maxsize(1500,1500)  # (width,height)

# win.config(background="Black") # Changes background colour of the screen

# # win.attributes("-alpha",0.5)
# win.attributes("-alpha",1)
# win.mainloop()

# # 2 How to make a window with some text 

# from tkinter import *
# win= Tk()
# win.title("***** Wscube Tech *****")
# win.geometry("800x800")
# win.minsize(400,400)
# win.maxsize(1500,1500)

# win.config(bg="Pink")
# label= Label(win, text="Welcome to Wscube Tech", bg="pink", fg="black",relief=SUNKEN)
# label.pack()
# win.mainloop()

# # 3 

# from tkinter import *
# win= Tk()
# win.title("***** Wscube Tech *****")
# win.geometry("800x800")
# win.minsize(400,400)
# win.maxsize(1500,1500)

# # win.config(bg="Pink")
# win["bg"]= "pink" # Another way to add background colour 
# label= Label(win, text="Welcome to Wscube Tech", bg="pink", fg="black",relief=SUNKEN)
# label.pack()
# win.mainloop()

# # 4
# from tkinter import *

# win= Tk()
# win.title("WsCube tech")
# win.attributes("-alpha",1)
# win.config(bg="Yellow")

# win.geometry("500x500+50+50")

# label= Label(win, text="Hello, My name is harry.",font="Arial 30 bold",bg="yellow",fg="Black",
#              relief= RAISED)
# label.pack()
# win.mainloop()

# # 5

# from tkinter import *

# win= Tk()
# win.title("WsCube tech")
# win.attributes("-alpha",1)
# win.config(bg="Yellow")

# win.geometry("500x500-50-50")

# label= Label(win, text="Hello, My name is harry.",font="Arial 30 bold",bg="yellow",fg="Black",
#              relief= RAISED)
# label.pack()
# win.mainloop()

# # 6

# from tkinter import *

# win= Tk()
# win.title("WsCube tech")
# win.attributes("-alpha",1)
# win.config(bg="Yellow")

# win.geometry("500x400+100+100")

# label= Label(win, text="Hello, My name is harry.",font="Arial 30 bold",bg="yellow",fg="Black",
#              relief= RAISED)
# label.pack()
# win.mainloop()

# # 7
# from tkinter import *

# win= Tk()

# width= 500
# height= 400

# sys_width= win.winfo_screenwidth()
# sys_height= win.winfo_screenheight()

# c_x= int(sys_width/2 - width/2)
# c_y= int(sys_height/2 - height/2)

# win.geometry("800x700-50-50")
# win.mainloop()

# # 8
# from tkinter import *

# win= Tk()
# width= 500
# height= 400

# sys_width= win.winfo_screenwidth()
# sys_height= win.winfo_screenheight()

# c_x= int(sys_width/2 - width/2)
# c_y= int(sys_height/2 - height/2)

# win.geometry(f"{sys_width}x{sys_height}+{c_x}+{c_y}")
# win.mainloop()

# # 9
# from tkinter import *

# win= Tk()
# width= 500
# height= 400
# win.config(bg="Yellow")
# sys_width= win.winfo_screenwidth()
# sys_height= win.winfo_screenheight()

# c_x= int(sys_width/2 - width/2)
# c_y= int(sys_height/2 - height/2)

# win.geometry(f"{sys_width}x{sys_height}+{c_x}+{c_y}")
# win.mainloop()

# # 10

# from tkinter import *
# win=Tk()

# win.title("***** WsCube Tech *****")
# win.attributes("-alpha",1)
# win.config(bg=("Navy Blue"))
# win.geometry("700x500")

# win.resizable(False,False)
# win.mainloop()

# # 11
# from tkinter import *
# win= Tk()

# win.title("WsCube tech")
# win.config(bg="lightblue")
# win.geometry("800x700")

# lab= Label(win,text="Hey, My Name is Harry.", font="Arial 30 bold", bg="lightblue",fg="black", relief=RAISED)
# lab.pack(padx=20,pady=20)

# bt= Button(win, text="Sumbit",fg="black",padx=5,pady=5,relief=RAISED)
# bt.pack()
# win.mainloop()

# 12

from tkinter import *
win= Tk()
win.title("WsCube Tech")
win.geometry("900x700")
win.minsize(400,400)
win.maxsize(1500,1500)
win.config(bg="Grey")

lab= Label(win, text="WsCube Tech", font="Arial 30 bold",bg="grey",relief=FLAT,fg="black",padx=5,pady=5)
lab.pack(ipadx=100,ipady=100)
win.mainloop()

#  13

from tkinter import *

win=Tk()
win.title("WsCube Tech")
win.config(bg="blue")
win.geometry('1500x1500')
win.minsize(1000,1000)
win.maxsize(2000,2000)

lab= Label(win, text="WsCube Tech", font="Arial 30 bold",bg="grey",relief=FLAT,fg="black",padx=5,pady=5)
lab.pack(ipadx=100,fill=X)
win.mainloop()

# 14

from tkinter import *

win= Tk()
win.title("WsCube Tech")
win.geometry("1000x1000")
win.minsize(500,500)
win.maxsize(2000,2000)

win.config(bg="yellow")
lab= Label(win, text="WsCube Tech", font="Arial 30 bold",bg="grey",relief=FLAT,fg="black",padx=5,pady=5)
lab.pack(ipadx=100,ipady=100,expand=True)

win.mainloop()

# 15
from tkinter import *

win= Tk()
win.title("WsCube Tech")
win.config(bg="Yellow")

lab= Label(win,text="WsCube", font="Arial 30 bold",bg="yellow",fg="black",relief=SUNKEN)
lab.pack(padx=20,pady=20,side="left")
lab1= Label(win, text="tech", font="Arial 30 bold", bg="yellow",fg="black",relief=SUNKEN)
lab1.pack()

win.mainloop()

#  16
from tkinter import *

win= Tk()
win.title("WsCube Tech")
win.config(bg="Yellow")

lab= Label(win,text="WsCube", font="Arial 30 bold",bg="yellow",fg="black",relief=SUNKEN)
lab.pack(padx=20,pady=20,side="left")
lab1= Label(win, text="tech", font="Arial 30 bold", bg="yellow",fg="black",relief=SUNKEN)
lab1.pack(padx=20,pady=20,side="left")

win.mainloop()

#  17
from tkinter import *

win= Tk()
win.title("WsCube Tech")
win.config(bg="Yellow")

lab= Label(win,text="WsCube", font="Arial 30 bold",bg="yellow",fg="black",relief=SUNKEN)
lab.pack(padx=20,pady=20,side="left")
lab1= Label(win, text="tech", font="Arial 30 bold", bg="yellow",fg="black",relief=SUNKEN)
lab1.pack(padx=20,pady=20,side="left")

win.mainloop()

# 18

from tkinter import *

win= Tk()
win.title("WsCube tech")
win.config(bg="yellow")
win.geometry("800x800")
win.minsize(400,400)
win.maxsize(1000,1000)

lab= Label(win,text="WsCube",font="Arial 30 bold",bg="Yellow",fg="black")
lab.grid(row=0,column=0)
lab= Label(win,text="WsCube",font="Arial 30 bold",bg="yellow",fg="black",relief=SUNKEN)
lab.grid(row=1,column=0)
win.mainloop()
