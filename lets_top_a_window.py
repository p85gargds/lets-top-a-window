# import nessecary libraries
from tkinter import *
# setting up the root window
root = Tk()
root.geometry('400x400')
root.title("main")
# function to open new(toplevel) window
def open_window():
    # setting up top window
    top = Toplevel()
    top.geometry('200x200')
    top.title("toplevel")
    # label in top window
    l2 = Label(top, text="This is a top level window")
    l2.pack()
    top.mainloop()
# button to open top window
l = Label(root, text="This is the main window")
btn = Button(root, text="Click to open a top level window", command=open_window)

# arranginig the widgets
l.pack()
btn.pack()
# start the GUI event loop
root.mainloop()