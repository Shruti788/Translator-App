from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

# Language dictionary
language_dict = {
    "Arabic": "ar",
    "Bengali": "bn",
    "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW",
    "Dutch": "nl",
    "English": "en",
    "French": "fr",
    "German": "de",
    "Gujarati": "gu",
    "Hindi": "hi",
    "Italian": "it",
    "Japanese": "ja",
    "Kannada": "kn",
    "Korean": "ko",
    "Marathi": "mr",
    "Nepali": "ne",
    "Punjabi": "pa",
    "Spanish": "es",
    "Tamil": "ta",
    "Telugu": "te",
    "Urdu": "ur",
}

language_names = sorted(list(language_dict.keys()))


# Translation function
def change(text="type", dest="Hindi"):
    try:
        dest_code = language_dict.get(dest.title(), "en")
        translated = GoogleTranslator(source="auto", target=dest_code).translate(text)
        return translated
    except Exception as e:
        return f"Translation failed: {str(e)}"


def translate_text():
    message = source_text.get(1.0, END).strip()
    if not message or message == "Enter text here...":
        dest_text.delete(1.0, END)
        dest_text.insert(END, "Please enter text to translate")
        return
    destination_language = dest_combobox.get()
    translated_text = change(text=message, dest=destination_language)
    dest_text.delete(1.0, END)
    dest_text.insert(END, translated_text)


def swap_languages():
    # Swap selected languages
    src = source_combobox.get()
    dest = dest_combobox.get()
    source_combobox.set(dest)
    dest_combobox.set(src)
    # Swap texts
    src_text_content = source_text.get(1.0, END)
    dest_text_content = dest_text.get(1.0, END)
    source_text.delete(1.0, END)
    source_text.insert(END, dest_text_content)
    dest_text.delete(1.0, END)
    dest_text.insert(END, src_text_content)


def clear_text():
    source_text.delete(1.0, END)
    dest_text.delete(1.0, END)
    add_placeholder()  # Reset placeholder


# Placeholder functions
def add_placeholder(event=None):
    if source_text.get("1.0", "end-1c") == "":
        source_text.insert("1.0", "Enter text here...")
        source_text.config(fg="grey")


def remove_placeholder(event=None):
    if source_text.get("1.0", "end-1c") == "Enter text here...":
        source_text.delete("1.0", "end")
        source_text.config(fg="black")


# Tkinter UI
root = Tk()
root.title("Text Translator")
root.geometry("600x550")
root.config(bg="#ECECEC")

title_label = Label(
    root, text="Language Translator", font=("Times New Roman", 24, "bold"), bg="#ECECEC"
)
title_label.place(x=150, y=20, height=40, width=300)

source_label = Label(
    root,
    text="Source Text",
    font=("Times New Roman", 16, "bold"),
    fg="black",
    bg="#ECECEC",
)
source_label.place(x=50, y=80, height=20, width=110)

source_text = Text(root, font=("Times New Roman", 16), wrap=WORD)
source_text.place(x=50, y=110, height=100, width=500)

# Bind placeholder
source_text.bind("<FocusIn>", remove_placeholder)
source_text.bind("<FocusOut>", add_placeholder)
add_placeholder()  # Show initially

source_combobox = ttk.Combobox(root, values=language_names)
source_combobox.place(x=50, y=230, height=30, width=150)
source_combobox.set("English")

translate_button = Button(root, text="Translate", relief=RAISED, command=translate_text)
translate_button.place(x=220, y=230, height=30, width=150)

dest_combobox = ttk.Combobox(root, values=language_names)
dest_combobox.place(x=400, y=230, height=30, width=150)
dest_combobox.set("Hindi")

swap_button = Button(root, text="⇄ Swap", command=swap_languages)
swap_button.place(x=160, y=270, height=30, width=120)

clear_button = Button(root, text="Clear Text", relief=RAISED, command=clear_text)
clear_button.place(x=300, y=270, height=30, width=120)

dest_label = Label(
    root, text="Translated Text", font=("Times New Roman", 16, "bold"), bg="#ECECEC"
)
dest_label.place(x=50, y=310, height=20, width=150)

dest_text = Text(root, font=("Times New Roman", 16), wrap=WORD)
dest_text.place(x=50, y=340, height=100, width=500)

root.mainloop()
