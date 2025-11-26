import json
with open("data.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        print(line.strip()) 

d = {i: lines[i] for i in range(len(lines))}
print(d)

student = {

  "name": "An",

  "age": 20,

  "scores": [8, 9, 7]

}

with open("students.json", "w") as json_file:
    json.dump(student, json_file, indent=4)
print("Dữ liệu file json")
with open("students.json", "r") as json_file:
    data = json.load(json_file)
    print(data)
    
    