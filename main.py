import tkinter
from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    title_label.config(text="Timer")
    canvas.itemconfig(timer_text, text="00:00")
    check_label.config(text="")
    global  reps
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global  reps
    reps += 1
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps == (1 or 3 or 5 or 7):
        count_down(work_sec)
        title_label.config(text="Work", fg=GREEN)
    elif reps == (2 or 4 or 6):
        count_down(short_break_sec)
        title_label.config(text="Break", fg=PINK)
    elif reps == 8:
        count_down(long_break_sec)
        title_label.config(text="Break", fg=RED)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):
    min = math.floor(count / 60)
    sec = count % 60

    if sec < 10:
        sec = f"0{sec}"
    elif min == 0:
        min = f"00"

    canvas.itemconfig(timer_text, text=f"{min}:{sec}")
    canvas.grid(row=1, column=1)
    if count > 0:
        global  timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = ""
        work_session = math.floor(reps/2)
        for _ in range(work_session):
            marks += "✓"

# ---------------------------- UI SETUP ------------------------------- #

window = tkinter.Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(width=200,height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", font=(FONT_NAME, 33, "bold"))
canvas.grid(row=1, column=1)

title_label = Label(text="Timer", font=(FONT_NAME, 40, "bold"), fg=GREEN, bg=YELLOW, highlightthickness=0)
title_label.grid(row=0, column=1)

check_label = Label(font=(FONT_NAME, 20, "bold"), fg=GREEN, bg=YELLOW, highlightthickness=0)
check_label.grid(row=3, column=1)

reset_button = Button(window, text="reset", highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

start_button = Button(window, text="start", highlightthickness=0, command=start_timer)
start_button.grid(row=2, column=0)

window.mainloop()
