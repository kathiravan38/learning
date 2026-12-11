import requests

url = "http://127.0.0.1:5000"

response = requests.get(url)

print(f"stutas: ", requests.status_code)

students = response.json()
for student in students:
    print(students)
