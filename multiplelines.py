sentences = [
    "Python is a programming language.",
    "I am learning Python.",
    "Python is easy to understand.",
    "File handling is useful.",
    "I am an MCA student."
]
with open("notes.txt", "w") as file:
    for sentence in sentences:
        file.write(sentence + "\n")
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
with open("notes.txt", "r") as file:
    lines = file.readlines()
    print("Total number of lines:", len(lines))
