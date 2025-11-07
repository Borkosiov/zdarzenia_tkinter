import tkinter as tk

def aktualizuj_wspolrzedne(event):
    # Uzupełnij kod tutaj
   coords_label.config(text=f"X: (X: {event.x}), Y{event.y}:)")

root = tk.Tk()
root.title("Śledzenie Myszki")
root.geometry("300x200")
root.bind('<Motion>', aktualizuj_wspolrzedne) 

coords_label = tk.Label(root, text="Pozycja: (X: ?, Y: ?)", font=('Arial', 14))
coords_label.pack(pady=50)

# Powiąż zdarzenie  z całym oknem (root)
# root.bind(...)

root.mainloop()