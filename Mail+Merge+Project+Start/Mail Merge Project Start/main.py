PLACEHOLDER = "[name]"

with open("./Input/Names/invited_names.txt") as  names_file:
    names  = names_file.readlines()


with open("./Input/Letters/starting_letter.txt") as txt_file:
    txt = txt_file.read()
    for name in names:
        strip_name = name.strip()
        new_letter = txt.replace(PLACEHOLDER,strip_name)
        with open(f"./Output/ReadyToSend/new_letter_of_{strip_name}.txt",mode="w") as completed_letter:
            completed_letter.write(new_letter)