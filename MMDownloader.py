import subprocess
import sys
import os
import gdown
import time
import shutil
import zipfile

user = os.path.expanduser("~")
roaming = os.path.join(user, "Appdata", "Roaming")
mcf = os.path.join(roaming, ".minecraft")
tlf = os.path.join(roaming, ".tlauncher")
vf = os.path.join(mcf, "versions")
if len(sys.argv) < 5:
    print("Eres tonto?")
    sys.exit()
def checks():
    if os.path.exists(mcf) and os.path.exists(tlf) and os.path.exists(vf):
        if not os.path.exists(os.path.join(vf, sys.argv[4])):
           return True
        else:
            print("Already Downloaded")
    else:
        print("Minecraft not found")
checked = checks()
def removeshit():
    shutil.rmtree(os.path.join(mcf, "temp"))
def download():
    if sys.argv[2] == "yes":
        if os.path.exists(os.path.join(mcf, "temp")):
            removeshit()
        os.makedirs(os.path.join(mcf, "temp"))
        tempf = os.path.join(mcf, "temp")
        gdown.download(sys.argv[3], output=os.path.join(mcf, "temp", "modpack.zip"))
        
        if not zipfile.is_zipfile(os.path.join(tempf, "modpack.zip")):
            removeshit()
            print("was corrupted, run this again")
            sys.exit()
        else:
            with zipfile.ZipFile(os.path.join(tempf, "modpack.zip")) as z:
                z.extractall(vf)
        removeshit()
        print(f"Everything went smoothly, modpack installed at {vf}, now restart Tlauncher")
    else:
        print("tu puta madre")
if sys.argv[1] == "yes":
    if checked == True:
        download()
else:
    print("hijoputa")



input("Press enter to exit")