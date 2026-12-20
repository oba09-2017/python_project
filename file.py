def open_file():
    file = open("text_file.txt", "r")
    content = file.read()
    print(content)
    file.close

def write_to_file():
    with open("text_file2.txt", "w") as file:
        file.write("this is a good time")
    print("file created sucessfully ")

def append_to_file():
   with open("text_file.txt", "a") as file:
      file.write("I am learning python")
   print("New content added")

open_file()


write_to_file()


append_to_file()



