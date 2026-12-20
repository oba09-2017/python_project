import journal as j
while True:
    print("=========JOURNAL========")
    print("""Options:
          1. write journal entry
          2. view all journal entries
          3. open single entry
          4. append to entry       
          """)
    
    option = input(" pick an option from 1 - 5")

    match option:
        case "1":
            j.write_journal_entry()
        case "2":
            j.view_journal_entries()
        case "3":
            id = input("enter the entry id")
            j.open_single_entry(id)
        case "4":
            id = input("enter the entry id") 
            content = input("enter a content to append")
            j.append_single_entry(id, content)
            print("Content added successfully")
        case"_":
            print("not a valid option")