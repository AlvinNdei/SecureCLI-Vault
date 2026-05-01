import json
import os
from encryption import encrypt_data, decrypt_data

FILE = "data.json"

def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_entry(site, username, password, key):
    data = load_data()

    encrypted_entry = {
        "site": site,
        "username": encrypt_data(username, key),
        "password": encrypt_data(password, key)
    }

    data.append(encrypted_entry)
    save_data(data)

def view_entries(key):
    data = load_data()

    for entry in data:
        print("\n---")
        print("Site:", entry["site"])
        print("Username:", decrypt_data(entry["username"], key))
        print("Password:", decrypt_data(entry["password"], key))

def search_entry(site_name, key):
    data = load_data()

    for entry in data:
        if entry["site"].lower() == site_name.lower():
            print("\nFound:")
            print("Username:", decrypt_data(entry["username"], key))
            print("Password:", decrypt_data(entry["password"], key))
            return

    print("No entry found.")