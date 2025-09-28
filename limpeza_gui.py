import os
import shutil
import subprocess
import tkinter as tk
from tkinter import messagebox

# Funções de limpeza
def remove_folder(path):
    try:
        if os.path.exists(path):
            shutil.rmtree(path, ignore_errors=True)
            print(f"Pasta apagada: {path}")
    except Exception as e:
        print(f"Erro ao apagar {path}: {e}")

def remove_files_in_folder(path):
    try:
        if os.path.exists(path):
            for root, dirs, files in os.walk(path):
                for file in files:
                    try:
                        os.remove(os.path.join(root, file))
                    except:
                        pass
            print(f"Arquivos removidos em: {path}")
    except Exception as e:
        print(f"Erro ao limpar {path}: {e}")

def executar_limpeza():
    logs = []

    if var_temp_win.get():
        remove_files_in_folder(os.path.join(os.environ['windir'], 'Temp'))
        remove_folder(os.path.join(os.environ['windir'], 'Temp'))
        logs.append("✔ Temporários do Windows apagados")

    if var_temp_user.get():
        remove_files_in_folder(os.environ['TEMP'])
        remove_folder(os.environ['TEMP'])
        logs.append("✔ Temporários do usuário apagados")

    if var_logs.get():
        remove_files_in_folder(os.path.join(os.environ['windir'], 'Logs'))
        logs.append("✔ Logs apagados")

    if var_update.get():
        try:
            subprocess.run("net stop wuauserv", shell=True)
            subprocess.run("net stop bits", shell=True)
            remove_folder(os.path.join(os.environ['windir'], "SoftwareDistribution", "Download"))
            subprocess.run("net start wuauserv", shell=True)
            subprocess.run("net start bits", shell=True)
            logs.append("✔ Cache do Windows Update apagado")
        except:
            logs.append("⚠ Erro ao limpar Windows Update")

    if var_cache.get():
        remove_folder(os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\INetCache"))
        logs.append("✔ Cache de navegador antigo apagado")

    if var_recycle.get():
        remove_folder(os.path.join(os.environ['systemdrive'], "$Recycle.bin"))
        logs.append("✔ Lixeira esvaziada")

    if not logs:
        messagebox.showinfo("Limpeza", "Nenhuma opção selecionada!")
    else:
        messagebox.showinfo("Limpeza concluída", "\n".join(logs))

# Criar janela
root = tk.Tk()
root.title("Painel do Volt ")
root.geometry("450x400")
root.configure(bg="black")

# Título
tk.Label(root, text="Painel do Volt ", font=("Arial", 16, "bold"), fg="blue", bg="black").pack(pady=10)
tk.Label(root, text="Selecione o que deseja limpar:", font=("Arial", 12, "bold"), fg="white", bg="black").pack(pady=5)

# Variáveis
var_temp_win = tk.BooleanVar()
var_temp_user = tk.BooleanVar()
var_logs = tk.BooleanVar()
var_update = tk.BooleanVar()
var_cache = tk.BooleanVar()
var_recycle = tk.BooleanVar()

# Checkboxes estilizados
tk.Checkbutton(root, text="Arquivos temporários do Windows", variable=var_temp_win, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Arquivos temporários do usuário", variable=var_temp_user, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Logs do Windows", variable=var_logs, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Cache do Windows Update", variable=var_update, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Cache de navegador antigo (IE/Edge)", variable=var_cache, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Lixeira", variable=var_recycle, fg="white", bg="black", selectcolor="black", activeforeground="blue", activebackground="black").pack(anchor="w", padx=20)

# Botão executar
tk.Button(root, text="Executar Limpeza", command=executar_limpeza, bg="blue", fg="white", font=("Arial", 11, "bold")).pack(pady=20)

root.mainloop()
