import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator
import pyperclip
from gtts import gTTS
import os

# Translator object
translator = Translator()

# Translate Function
def translate_text():
    try:
        source = source_lang.get()
        target = target_lang.get()
        text = input_text.get("1.0", tk.END).strip()
        
        if not text:
            messagebox.showwarning("Input Error", "Please enter text to translate!")
            return
        
        # Perform translation
        result = translator.translate(text, src=source, dest=target)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, result.text)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed!\n{str(e)}")

# Copy Function
def copy_to_clipboard():
    translated = output_text.get("1.0", tk.END).strip()
    if translated:
        pyperclip.copy(translated)
        messagebox.showinfo("Copied", "Text copied to clipboard!")

# Text-to-Speech Function
def speak_text():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        try:
            tts = gTTS(text=text, lang=target_lang.get())
            tts.save("output.mp3")
            os.system("start output.mp3")  # Windows (use "afplay" for Mac, "mpg321" for Linux)
        except Exception as e:
            messagebox.showerror("Error", f"Text-to-Speech failed!\n{str(e)}")

# GUI Setup
root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("650x450")
root.resizable(False, False)

# Input label & field
tk.Label(root, text="Enter Text:", font=("Arial", 12, "bold")).pack(pady=5)
input_text = tk.Text(root, height=6, width=75, font=("Arial", 11))
input_text.pack()

# Language selection frame
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Source Language:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
source_lang = ttk.Combobox(frame, values=["en", "hi", "fr", "de", "es", "ta", "mr", "zh-cn"], width=12)
source_lang.set("en")  # default English
source_lang.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Target Language:", font=("Arial", 10)).grid(row=0, column=2, padx=5)
target_lang = ttk.Combobox(frame, values=["en", "hi", "fr", "de", "es", "ta", "mr", "zh-cn"], width=12)
target_lang.set("hi")  # default Hindi
target_lang.grid(row=0, column=3, padx=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Translate", command=translate_text, bg="lightblue", font=("Arial", 10, "bold"), width=12).grid(row=0, column=0, padx=10)
tk.Button(button_frame, text="Copy", command=copy_to_clipboard, bg="lightgreen", font=("Arial", 10, "bold"), width=12).grid(row=0, column=1, padx=10)
tk.Button(button_frame, text="Speak", command=speak_text, bg="orange", font=("Arial", 10, "bold"), width=12).grid(row=0, column=2, padx=10)

# Output label & field
tk.Label(root, text="Translated Text:", font=("Arial", 12, "bold")).pack(pady=5)
output_text = tk.Text(root, height=6, width=75, font=("Arial", 11))
output_text.pack()

# Run the app
root.mainloop()
