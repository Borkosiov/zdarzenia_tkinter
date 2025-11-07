import tkinter as tk

def obsluga_najazdu(event):
    status_panel['background'] = 'yellow'
    status_panel['text'] = 'UZBROJENIE MOŻLIWE'

def na_kliknieciu(event):
    # Uzupełnij logikę dla kliknięcia
    status_panel['background'] = 'red'
    status_panel['text'] = 'SYSTEM UZBROJONY'


def na_opuszczeniu(event):
    # Uzupełnij logikę dla opuszczenia
    status_panel['background'] = 'green'
    status_panel['text'] = 'SYSTEM ROZBROJONY'

root = tk.Tk()
root.title("Panel Alarmowy")
root.geometry("350x150")

status_panel = tk.Label(
    root, 
    text="SYSTEM ROZBROJONY", 
    bg="green", 
    fg="white", 
    font=('Arial', 16, 'bold'),
    width=25,
    height=3
)
status_panel.pack(padx=20, pady=20)

# Powiązanie zdarzeń
status_panel.bind("<Motion>", (obsluga_najazdu))
status_panel.bind("<Leave>", (na_opuszczeniu))
status_panel.bind("<Button-1>", (na_kliknieciu))

root.mainloop()