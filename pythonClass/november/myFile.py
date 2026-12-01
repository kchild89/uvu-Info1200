# myFile = open("info.txt", "r")
# content = myFile.read()

# print(content)
# myFile.close


# with open("info2.txt", "w") as myfile2:
#     myfile2.write("Hellooooo!!!!!")



# members = ["John Cleese", 
#            "Eric Idle"]

# with open("member.txt", "w") as file:
#     for m in members:
#         file.write(f"{m}\n")    


# members = []    
# with open("members.txt") as file:
#     for line in file:
#         line =line.replace("\n", "")
#         members.append(line)
                       
# print(members)        



# import csv 

# movies = [
#     ["Monty Python and the Holy Grail", 1975],
#     ["Cat on a Hot Tin Roof", 1958], 
#     ["On the Waterfront", 1954] 
# ]

# with open("movies.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerows(movies)


# with open("movies.csv", newline="") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(f"{row[0]} ({row[1]})")



import pickle 

movies = [
    ["Monty Python and the Holy Grail", 1975],
    ["Cat on a Hot Tin Roof", 1958], 
    ["On the Waterfront", 1954] 
]

# write (pickle) to binary file
with open("movies.bin", "wb") as file:
    pickle.dump(movies, file)

# read (pickle) to 
print(movies)
with open("movies.bin", "rb") as file:
    pickle.load(file)

print(movies)

