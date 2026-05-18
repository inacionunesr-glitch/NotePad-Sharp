from tkinter import*
from tkinter import messagebox, filedialog, simpledialog
import json
import os

configs = {
    "font_size" : 12,
    "Current_Color" : "Light",
}

if not os.path.exists("configs.json"):
    with open("configs.json", "w") as arquivo:
        json.dump(configs, arquivo, indent=4)

with open("configs.json", "r") as arquivo:
    configs = json.load(arquivo)

root = Tk()

root.title("NotePad #")
root.geometry("500x500")
color_mode = configs["Current_Color"]
if color_mode == "Light":
    root.config(bg="#E6E6E6")
else:
    root.config(bg="#1D1D1D")

text = Text(root,font=("bold", configs["font_size"]),height=500,width=500)
text.place(x=0,y=25)

with open('configs.json', 'r', encoding='utf-8') as arquivo:
    conteudo = json.load(arquivo)
    color = conteudo.get("Current_Color")
    if color == "Light":
        text.config(bg="#FFFFFF")
        text.config(fg="#000000")
    else:
        text.config(bg="#1D1D1D")
        text.config(fg="#FFFFFF")

def B1():

    warning = messagebox.askyesno("Warning", "Loading a File Will Overwrite Your Current Text, Are You Sure About It?")
    
    if warning:
        Open_File = filedialog.askopenfile(
        mode='r',
        title="Selecione um arquivo",
        filetypes=(("Documentos de Texto", "*.txt"),("Arquivos Json", "*.json"), ("Todos os arquivos", "*.*"))
        )

        if Open_File:
            text.delete("1.0", END)

            content = Open_File.read()
            text.insert("1.0",content)


def B2():
    Save_File = filedialog.asksaveasfile(
        mode="w",
        defaultextension=".txt",
        title="Salvar Em",
        filetypes=(("Documentos de Texto", "*.txt"),("Arquivos Json", "*.json"), ("Todos os arquivos", "*.*"))
    )

    if Save_File is not None:
        conteudo = text.get("1.0", END)

        Save_File.write(conteudo)
        Save_File.close()

def B3():
    with open("configs.json", "r") as arquivo:
        configs = json.load(arquivo)
    
    frame = Toplevel(root)
    frame.title("Edit")
    frame.geometry("400x300")
    frame.resizable(False, False)

    color_mode = configs["Current_Color"]

    if color_mode == "Light":
        frame.config(bg="#E6E6E6")
    else:
        frame.config(bg="#1D1D1D")

    size_label = Label(frame,font=("Arial Bold", 14, "bold"),text="Font Size:")
    size_label.grid(row=0, column=0)

    font_sizes = Listbox(frame)

    def Change_Color():
        with open('configs.json', 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            Current_Mode = dados.get("Current_Color")

            if Current_Mode == "Light":
                configs["Current_Color"] = "Dark"
                with open('configs.json', 'w', encoding='utf-8') as arquivo:
                    Color_Mode.config(text="Dark Mode")
                    json.dump(configs,arquivo, indent=4)
            else:
                configs["Current_Color"] = "Light"
                with open('configs.json', 'w', encoding='utf-8') as arquivo:
                    Color_Mode.config(text="Light Mode")
                    json.dump(configs,arquivo, indent=4)

    Color_Mode = Button(frame,text="Light Mode", font=("bold", 14),command=Change_Color)
    Color_Mode.grid(row=0,column=2)

    with open('configs.json', 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    if dados["Current_Color"] == "Dark":
        Color_Mode.config(text="Dark Mode")
    else:
        Color_Mode.config(text="Light Mode")

    font_sizes.insert(END, 2)
    font_sizes.insert(END, 4)
    font_sizes.insert(END, 6)
    font_sizes.insert(END, 8)
    font_sizes.insert(END, 10)
    font_sizes.insert(END, 12)
    font_sizes.insert(END, 14)
    font_sizes.insert(END, 16)
    font_sizes.insert(END, 32)
    font_sizes.insert(END, 64)

    font_sizes.grid(row=1, column=0)

    sizes = [2,4,6,8,10,12,14,16,32,64]

    with open("configs.json", "r") as arquivo:
        conteudo = json.load(arquivo)
        tamanho = conteudo["font_size"]
    
    index = sizes.index(tamanho)

    font_sizes.selection_set(index)
    font_sizes.activate(index)

    def Apply():

        with open("configs.json", "r") as arquivo:
            conteudo = json.load(arquivo)
            if conteudo["Current_Color"] == "Light":
                root.config(bg="#FFFFFF")
                text.config(bg="#FFFFFF")
                text.config(fg="#000000")
                frame.config(bg="#FFFFFF")
                size_label.config(bg="#FFFFFF")
                size_label.config(fg="#000000")
            else:
                root.config(bg="#1D1D1D")
                frame.config(bg="#1D1D1D")
                text.config(bg="#1D1D1D")
                text.config(fg="#FFFFFF")
                size_label.config(bg="#1D1D1D")
                size_label.config(fg="#FFFFFF")

        configs["font_size"] = int(font_sizes.get(font_sizes.curselection()))

        text.config(font=("bold", configs["font_size"]))

        with open("configs.json", "w") as arquivo:
            json.dump(configs, arquivo, indent=4)

    ApplyButton = Button(frame,font=("Arial Bold", 16, "bold"), text="Apply",command=Apply)
    ApplyButton.place(x=165, y=235)

button1 = Button(root,text="Open File", font=("Arial Bold", 8, "bold"),command=B1)
button1.grid(row=0, column=0)

button2 = Button(root,text="Save File", font=("Arial Bold", 8, "bold"),command=B2)
button2.grid(row=0, column=1)

button3 = Button(root,text="Edit", font=("Arial Bold", 8, "bold"), width=7,command=B3)
button3.grid(row=0, column=2)

root.mainloop()