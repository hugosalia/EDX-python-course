# Dictionares below.
students = {
    "Hermione": "Gryffindor",
    "Harry":"Gryffindor",
    "Ron":"Gryffindor",
    "Draco":"Slytherin"
}
#Hermione is the key, and Gryffindor is the value and so on.

#print (students["Hermione"])
# It will give the value associated with that key: Gryffindor

#for student in students:
#    print(student)
# for loop in python give the keys

for student in students:
    print(student, students[student], sep =", ")