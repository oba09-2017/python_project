import json

with open("journal_entries.json", "r") as file:
    journal_entries = json.load(file)

entrys = {
    "1":  "entry091.txt",
    "2":  "entry190.txt"
}
with open("journal_entries.json", "w") as file:
    json.dump(entrys, file, indent=2)
    