import json

student = {
    "name": "Harithra",
    "department": "CSE"
}

data = json.dumps(student)

print(data)

result = json.loads(data)

print(result["name"])