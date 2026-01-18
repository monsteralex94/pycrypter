from cryptography.fernet import Fernet
from pathlib import Path
import os

key = Path("fernet.key").read_bytes()
f = Fernet(key)
special = ["encrypter.py", "decrypter.py", "fernet.key"]

def decrypt(file):
    filep = Path(file)
    filep.write_bytes(f.decrypt(filep.read_bytes()))

def rec(curr_path):
    for thing in os.listdir(curr_path):
        if thing in special: continue
        
        curr_thing = curr_path + "/" + thing

        if os.path.isdir(curr_thing):
            rec(curr_thing)
        elif os.path.isfile(curr_thing):
            decrypt(curr_thing)


for thing in os.listdir():
    if thing in special: continue

    if os.path.isdir(thing):
        rec(thing)
    elif os.path.isfile(thing):
        decrypt(thing)
