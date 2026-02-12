import tkinter as tk
from pickle import GLOBAL
from tkinter import messagebox


def get_input(entry_widget):
    input_text = entry_widget.get()
    print("User input:", input_text)
    return input_text


def set_key(entry_widget):
    key = get_input(entry_widget)


def create_button(window, title):
    button = tk.Button(window, text=title, command=lambda: print("Button clicked!", button.destroy()))
    return button

def button_clicked(widget1,widget2,widget3,bool):
    widget3.delete(0, tk.END)
    if bool:
        widget3.insert(0, encrypt(get_input(widget1), get_input(widget2)))
    else:
        widget3.insert(0, decrypt(get_input(widget1), get_input(widget2)))

def create_window():
    window = tk.Tk()
    window.title("Vigenère Cipher encoder/decoder")
    window.geometry("1000x800")

    label = tk.Label(window, text="Vigenère Cipher")
    label.pack(pady=20)

    display_cipher(window)

    key = "test"

    label = tk.Label(window, text="Encryption / Decryption KEY")
    label.pack()

    key_widget = tk.Entry(window, width=100)
    key_widget.insert(0, key)
    key_widget.pack()

    label = tk.Label(window, text="  ")
    label.pack()

    entry_widget = tk.Entry(window, width=100)
    entry_widget.pack(pady=10)

    button_encrypt = tk.Button(window, text="Encrypt", command=lambda: button_clicked(entry_widget, key_widget, dentry_widget,True))
    button_encrypt.pack()

    dentry_widget = tk.Entry(window, width=100)
    dentry_widget.pack(pady=10)

    submit_button = tk.Button(window, text="Decrypt", command=lambda: button_clicked(dentry_widget, key_widget, entry_widget,False))
    submit_button.pack(pady=5)

    """ 
    entry_widget = tk.Entry(window, width=100)
    entry_widget.pack(pady=10)
    try:
        button_encrypt =  tk.Button(window, text="Encrypt", command=lambda: encrypt(get_input(entry_widget), "test"))
        button_encrypt.pack()
    except:
        messagebox.showerror("Error","Something went wrong.")
    button_decrypt = create_button(window, "Decrypt",command=get_input())
    button_decrypt.pack()


    """

    # display_cipher_window(window)

    window.mainloop()


def display_cipher(window):
    text_widget = tk.Text(window, height=30, width=120)
    text_widget.pack()

    for n in range(26):
        create_line(n, text_widget)


def RED(text, char):
    text.tag_configure("red_tag", foreground="red")
    text.insert(tk.END, char, "red_tag")


def create_line(counter, text_widget):
    if counter == 0:
        frist_line(text_widget)
    RED(text_widget, "| ")
    text_widget.insert(tk.END, chr(counter + 65))
    for n in range(26):
        RED(text_widget, " | ")
        text_widget.insert(tk.END, chr(((counter + n) % 26) + 65))
    text_widget.insert(tk.END, "\n")


def frist_line(text_widget):
    RED(text_widget, "|  ")
    for n in range(26):
        RED(text_widget, " | ")
        text_widget.insert(tk.END, chr((n) + 65))
    text_widget.insert(tk.END, "\n")
    for i in range(108):
        RED(text_widget, "-")
    text_widget.insert(tk.END, "\n")


def encrypt(target, key):
    key = sycn_key(target, key)
    temp = ''
    for n in range(len(target)):
        temp += get_encrypt_key(target[n], key[n])
    print(temp)
    return temp


def decrypt(cipher, key):
    key = sycn_key(cipher, key)
    temp = ''
    for n in range(len(cipher)):
        temp += get_decrypt_key(cipher[n], key[n])
    print(temp)
    return temp


def get_encrypt_key(target, key):
    if islet(target):
        n = ord(target) - 97
        i = ord(key) - 97
        return chr(((n + i) % 26) + 97)
    return target


def get_decrypt_key(cipher, key):
    if islet(cipher):
        n = ord(cipher) - 97
        i = ord(key) - 97
        return chr(((n - i + 26) % 26) + 97)
    return cipher


def sycn_key(target, key):
    temp = ''
    counter = 0
    for n in range(len(target)):
        if islet(target[n]):
            temp += key[(counter % len(key))]
            counter += 1
        else:
            temp += target[n]
    return temp


def islet(char):
    if ord(char.lower()) >= 97 and ord(char.lower()) <= 122:
        return True
    return False


def letter_to_index(letter, alphabet):
    return alphabet.index(letter)


def index_to_letter(index, alphabet):
    return alphabet[index]


trial = encrypt("this is a test for divinity", "test")

print(trial)
print(decrypt(trial, "test"))

if __name__ == "__main__":
    create_window()

