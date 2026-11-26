
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import requests
from requests import RequestException

from api_client import (
    create_character,
    get_character,
    get_characters,
    update_character,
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

characters = []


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


# Get all characters
def get_all_characters():
    return characters


# Add character to the list
def add_characters(Character, Class, Realm, Level):

    Character_data = {
        "name": Character,
        "class": Class,
        "realm": Realm,
        "level": Level
    }

    characters.append(Character_data)


# Refresh character list
def refresh_list():

    Character_list.delete(0, tk.END)

    for Character in get_all_characters():

        text = f"{Character['name']} - {Character['class']} - {Character['realm']} (Level {Character['level']})"

        Character_list.insert(tk.END, text)


# Delete selected character
def delete_character():

    selected = Character_list.curselection()

    if selected:
        index = selected[0]

        characters.pop(index)

        refresh_list()

    else:
        messagebox.showwarning(
            "No selection",
            "Please select a character to delete."
        )


# Character listbox
Character_list = tk.Listbox(window, width=55, height=10)
Character_list.grid(row=5, column=0, columnspan=2, padx=5, pady=3)


# Save character
def save_Characters():

    Character = Character_entry.get()
    Class = Class_box.get()
    Realm = Realm_box.get()
    Level = Level_box.get()

    add_characters(Character, Class, Realm, Level)

    refresh_list()

    Character_entry.delete(0, tk.END)


# Add character button
add_button = tk.Button(
    window,
    text="Add character",
    command=save_Characters
)

add_button.grid(row=4, column=1, sticky="w", padx=5, pady=3)


# Delete character button
delete_button = tk.Button(
    window,
    text="Delete character",
    command=delete_character
)

delete_button.grid(row=6, column=0, sticky="w", padx=5, pady=3)


window.mainloop()
