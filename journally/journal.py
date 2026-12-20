
# Notes
# 1. write a journal entry and save it in a file
# 2. check all our journal entries 
# 3. view our journal entries
# 4. append something to our journal entries
# 5. delete a journal entry

# Todo today:
# put journal entries in a folder
# add a title to the journal entry

import json

journal_entries = {}

# Load the json file if it exists
try:
    with open("journal_entries.json", "r") as file:
        journal_entries = json.load(file)
        print("Journal entries found")
except FileNotFoundError:
    print("Journal entries doesn't exist yet")


# Step 1:
# Write into a journal entry

def write_journal_entry():
    title = input("What is the title of your entry?: ") 
    content = input("enter your entry content: ")

    id = len(journal_entries) + 1

    # method chaining: This is using multiple methods in sequence (i.e back to back)
    # "a very good friday" => "a_very_good_friday"
    title_edited = title.lower().split() # ["a", "very", "good", "friday"]
    filename_title = "_".join(title_edited)


    entry_filename = f"entries/{filename_title}.txt"

    with open(entry_filename, "w") as file:
        file.write(content)

    # save journal entry into dict
    journal_entries[id] = entry_filename

    # save journal entries dict to json file
    with open("journal_entries.json", "w") as file:
        json.dump(journal_entries, file, indent=2)

    print(journal_entries)



def view_journal_entries():
    for id, file_path in journal_entries.items():
        print("Entry id: ", id)
        print("Entry path: ", file_path)

def open_single_entry(id):
    journal_entry = journal_entries[str(id)]
    with open(journal_entry, "r") as file:
        content = file.read()
        print(content)


def append_single_entry(id, content):
    journal_entry = journal_entries[str(id)]

    with open(journal_entry, "a") as file:
        file.write(content)

