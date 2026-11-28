import tkinter as tk
from tkinter import * 
def encrypt(text, key):
    result = ""
    for char in text:
        result += chr(ord(char) + key)  
    return result
def decrypt(text, key):
    result = ""
    for char in text:
        result += chr(ord(char) - key)  
    return result
def encrypt_text():
    text = entry_text.get("1.0", tk.END).strip()
    key = int(entry_key.get())
    result = encrypt(text, key)
    label_result.config(text="Encrypted: " + result)
    file = open("encrypted.txt", "w")
    file.write(result)
    file.close()
def decrypt_text():
    file = open("encrypted.txt", "r")
    text = file.read()
    file.close()
    key = int(entry_key.get())
    result = decrypt(text, key)
    label_result.config(text="Decrypted: " + result)
    file = open("decrypted.txt", "w")
    file.write(result)
    file.close()
def clear_all():
    entry_text.delete("1.0", tk.END)
    entry_key.delete(0, tk.END)
    label_result.config(text="")
root = tk.Tk()
root.title("Safaa Younus Mulla(58)")
root.geometry("500x400")
tk.Label(root, text="Enter Text:").pack()
entry_text = tk.Text(root, height=5, width=50)
entry_text.pack()
tk.Label(root, text="Enter Key (number):").pack()
entry_key = tk.Entry(root,show='*')
entry_key.pack()
tk.Button(root, text="Encrypt & Save", command=encrypt_text).pack()
tk.Button(root, text="Decrypt from File", command=decrypt_text).pack()
tk.Button(root, text="Clear", command=clear_all).pack()
label_result = tk.Label(root, text="")
label_result.pack()
root.mainloop()
