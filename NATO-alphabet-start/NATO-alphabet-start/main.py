student_dict = {
    "student": ["Angela", "James", "Lily"], 
    "score": [56, 76, 98]
}

#Looping through dictionaries:
for (key, value) in student_dict.items():
    #Access key and value
    pass

import pandas
student_data_frame = pandas.DataFrame(student_dict)

#Loop through rows of a data frame
for (index, row) in student_data_frame.iterrows():
    #Access index and row
    #Access row.student or row.score
     pass

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

data = pandas.read_csv("nato_phonetic_alphabet.csv")
df = pandas.DataFrame(data)
dic = {row.letter: row.code for (index, row) in df.iterrows()}

def rerun():
    word = input("Entre the word").upper()


    try:
        data_list = [dic[letter] for letter in word]
    except KeyError:
        print("Sorry entre only alphabets ")
        rerun()
    else:
        print(data_list)
rerun()
