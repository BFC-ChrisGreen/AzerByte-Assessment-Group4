
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

from api_client import (
    create_character,
    get_character,
    get_characters,
    update_character,
    delete_character,
)

window = tk.Tk()
window.title("tk pract")
window.geometry("620x500")

# Background image
background_image = Image.open("client/UIbackground.png")
background_image = background_image.resize((620, 500))

background_photo = ImageTk.PhotoImage(background_image)

background_label = tk.Label(window, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

Class = ["Warrior", "Rogue", "Mage", "Priest", "Ranger"]
Realm = ["Emberfall", "Ironhollow", "Moonspire", "Stormwatch"]


# Character Name
Character_label = tk.Label(window, text="Character Name")
Character_label.grid(row=0, column=0, sticky="w", padx=5, pady=3)

Character_entry = tk.Entry(window, width=30)
Character_entry.grid(row=0, column=1, sticky="w", padx=5, pady=3)


# Class selection
Class_label = tk.Label(window, text="Class")
Class_label.grid(row=1, column=0, sticky="w", padx=5, pady=3)

Class_box = ttk.Combobox(
    window,
    values=Class,
    state="readonly"
)
Class_box.grid(row=1, column=1, sticky="w", padx=5, pady=3)


# Realm selection
Realm_label = tk.Label(window, text="Realm")
Realm_label.grid(row=2, column=0, sticky="w", padx=5, pady=3)

Realm_box = ttk.Combobox(
    window,
    values=Realm,
    state="readonly"
)
Realm_box.grid(row=2, column=1, sticky="w", padx=5, pady=3)


# Level selection
Level_label = tk.Label(window, text="Level")
Level_label.grid(row=3, column=0, sticky="w", padx=5, pady=3)

Level_box = tk.Spinbox(window, from_=1, to=10, width=5)
Level_box.grid(row=3, column=1, sticky="w", padx=5, pady=3)


# Get all characters from database
def get_all_characters():

    characters, error = get_characters()

    if error:
        messagebox.showerror("Database error", error)
        return []

    return characters


# Refresh character list
def refresh_list():

    Character_list.delete(0, tk.END)

    characters = get_all_characters()

    for Character in characters:

        text = (
            f"{Character['character_id']}: "
            f"{Character['name']} - "
            f"{Character['character_class']} - "
            f"{Character['realm']} "
            f"(Level {Character['level']})"
        )

        Character_list.insert(tk.END, text)


# Add character to database
def save_Characters():

    Character = Character_entry.get().strip()
    Class = Class_box.get()
    Realm = Realm_box.get()

    try:
        Level = int(Level_box.get())
    except ValueError:
        messagebox.showwarning(
            "Invalid level",
            "Please enter a valid level."
        )
        return

    if not Character or not Class or not Realm:
        messagebox.showwarning(
            "Missing information",
            "Please complete all character details."
        )
        return

    Character_data = {
        "name": Character,
        "character_class": Class,
        "realm": Realm,
        "level": Level
    }

    character, error = create_character(Character_data)

    if error:
        messagebox.showerror("Database error", error)
        return

    messagebox.showinfo(
        "Success",
        "Character created successfully."
    )

    Character_entry.delete(0, tk.END)

    refresh_list()


# Delete selected character
def remove_character():

    selected = Character_list.curselection()

    if selected:

        index = selected[0]

        character_text = Character_list.get(index)
        

        character_id = int(character_text.split(":")[0])
        print(character_id)

        confirm = messagebox.askyesno(
            "Delete character",
            "Are you sure you want to delete this character?"
        )

        if not confirm:
            return

        character, error = delete_character(character_id)

        if error:
            messagebox.showerror("Database error", error)
            return

        messagebox.showinfo(
            "Success",
            "Character deleted successfully."
        )

        refresh_list()

    else:
        messagebox.showwarning(
            "No selection",
            "Please select a character to delete."
        )


# Character listbox
Character_list = tk.Listbox(window, width=55, height=10)
Character_list.grid(
    row=5,
    column=0,
    columnspan=2,
    padx=5,
    pady=3
)


# Add character button
add_button = tk.Button(
    window,
    text="Add character",
    command=save_Characters
)

add_button.grid(
    row=4,
    column=1,
    sticky="w",
    padx=5,
    pady=3
)


# Delete character button
delete_button = tk.Button(
    window,
    text="Delete character",
    command=remove_character
)

delete_button.grid(
    row=6,
    column=0,
    sticky="w",
    padx=5,
    pady=3
)


# Load characters from database when program starts
refresh_list()

window.mainloop()

