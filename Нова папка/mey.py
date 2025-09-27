from customtkinter import *
from random import randint

def change_btn_pos():
    x_random = randint(0, win.winfo_width() - bth_no.winfo_width())
    y_random = randint(0, win.winfo_height() - bth_no.winfo_height())
    btn_no.place(x=x_random, y=y_random)

def show_win():
    win2 = CTk()
    win2.geometry("200x100")
    win2.title("Moї вітання")
    label_win = CTkLabel(win2, text = "Дуже приємно чути!!!" , font = ("Arial", 17, "bold"))
    label_win.place(pady = 0)
    win2.mainloop()

    win = CTk()
    win.geometry("400x300")
    win.title("Cоціальне опитування")
    label = CTkLabel(win, text = "Чи подопається тоі навчатись у школі Logika?", font = ("Arial", 14, "bold"))
    label.place(pady = 40)


