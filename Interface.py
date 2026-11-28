from tkinter import messagebox
import tkinter as tk
from tkinter import ttk
import subprocess
import os
from tkinter import filedialog
import shutil
import zipfile
import time
main = tk.Tk()
user = os.path.expanduser("~")
roaming = os.path.join(user, "Appdata", "Roaming")
mcf = os.path.join(roaming, ".minecraft")
tlf = os.path.join(roaming, ".tlauncher")
vf = os.path.join(mcf, "versions")
changed = False

pages = ttk.Notebook(main)
pages.pack(fill="both", expand=True)
maintab = ttk.Frame(pages)
managetab = tk.Frame(pages)

pages.add(maintab, text="Install")
pages.add(managetab, text="Manage")

#Main

main.title("Modpack Manager")
main.geometry("400x450")
title = tk.Label(maintab, text="Modpack Installer", font=("Arial", 14))
title.pack(pady=10)

tk.Label(maintab, text="Drive link:").pack()
boxlink = tk.Entry(maintab, width=40)
boxlink.pack(pady=5)
tk.Label(maintab, text="Modpack name").pack()
boxname = tk.Entry(maintab, width=40)
boxname.pack(pady=5)




#Manage


mplist = tk.Listbox(managetab, width=40, height=12)
mplist.pack(pady=5)

def updatelist():
    mplist.delete(0, tk.END)
    for pack in os.listdir(vf):
        mplist.insert(tk.END, pack)
modlist = tk.Listbox(managetab, width=40, height=12)

def getactivemodpack():
    activemodpack = mplist.get(tk.ACTIVE)
    return activemodpack



def modupdate():
    activemodpack = getactivemodpack()
    mods_path = os.path.join(vf, activemodpack, "mods")
    if not activemodpack or not os.path.exists(mods_path):
        messagebox.showerror("Error", "No 'mods' folder found in this version.")
        return
    modlist.delete(0, tk.END)
    for mod in os.listdir(mods_path):
        modlist.insert(tk.END, mod)
    modseltab()


def allout():
    modlist.pack_forget()
    cmodbutton.pack_forget()
    modbackbutton.pack_forget()
    mplist.pack_forget()
    mpinsbutton.pack_forget()
    insbutton.pack_forget()
    delbutton.pack_forget()


def restore1():
    mainmanagetab()


modbackbutton = tk.Button(managetab, text="Back", command=restore1)
def getcm():
    modpick = modlist.get(tk.ACTIVE)
    return modpick

def mainmanagetab():
    allout()
    mplist.pack(pady=5)
    cmodbutton.pack(pady=5)
    mpinsbutton.pack(pady=5)

def modseltab():
    allout()
    modlist.pack(pady=5)
    insbutton.pack(pady=5)
    delbutton.pack(pady=5)
    modbackbutton.pack(pady=5)


def delmod():
    modpick = getcm()
    modpackpick = getactivemodpack()
    if not modpick:
        return
    allout()
    confirmation = messagebox.askyesno("Confirmation", f"Are you sure you want to delete {modpick}?")
    if confirmation == True:
        os.remove(os.path.join(vf, modpackpick, "mods", modpick))
        messagebox.showinfo("Sucess!", f"{modpick} has been deleted")
        modupdate()
    else:
        modseltab()

def installmod():
    modpackpick = getactivemodpack()
    mods = filedialog.askopenfilenames(title="Pick mods", filetypes=[("Minecraft Mods", "*.jar")])
    for mod in mods:
        confirmation = messagebox.askyesno("Confirmation", f"Are you sure you want to download {mod}?")
        destination = os.path.join(vf, modpackpick, "mods")
        if confirmation == True:
            shutil.move(mod, destination)
            messagebox.showinfo("Sucess!", f"{mod} has been installed in {modpackpick}")
    if mods:
        modupdate()


def installmodpackzipver():
    mptoinstall = filedialog.askopenfilename(title="Pick modpack", filetypes=[("Minecraft Modpack", "*.zip")])
    if mptoinstall:
        with zipfile.ZipFile(mptoinstall, "r") as z:
            z.extractall(vf)
        updatelist()


mpinsbutton = tk.Button(managetab, text="Install modpack (.zip)", command=installmodpackzipver)
insbutton = tk.Button(managetab, text="Install mod (need .jar)", command=installmod)
delbutton = tk.Button(managetab, text="Delete mod", command=delmod)

cmodbutton = tk.Button(managetab, text="Mods", command=modupdate)
cmodbutton.pack(pady=5)
mpinsbutton.pack(pady=5)















def install():
    link = boxlink.get()
    name = boxname.get()
    subprocess.Popen(["python","MMDownloader.py", "yes", "yes", link, name])


ibutton = tk.Button(maintab, text="Install", command=install)
ibutton.pack(pady=10)


updatelist()











main.mainloop()

