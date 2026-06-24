# List of dictionaries. Hermione has her own dictionary, with name, house and patronus as keys.

students = [
    {"name": "Hermione", "house":"Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house":"Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house":"Gryffindor", "patronus": "Jack Russel terrier"},
    {"name": "Draco", "house":"Slytherin", "patronus": None}
]
# None is absence of value.
# We can do also for loops inside list of dictionaries such as below.
for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")