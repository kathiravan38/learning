import requests

while True:
    print("\n***student management api***")
    print("1.home page\n2.get all student\n3.get particular student\n4.add student(post)\n5.update student(put)\n6.update student(patch)\n7.delete student\n8.exit")
    choose = int(input("Enter your choose(1-8): "))
    
    match choose:
        case 1:
            response = requests.get("http://127.0.0.1:5000")
            print("status: ", response.status_code)
            print(response.json())

        case 2:
            response = requests.get("http://127.0.0.1:5000/students")
            users = response.json()
            print("status: ", response.status_code)
            for user in users:
                print(f"{user}")

        case 3:
            id = int(input("enter the student id: "))
            response = requests.get(f"http://127.0.0.1:5000/students/{id}")
            print("status: ", response.status_code)
            print(response.json())

        case 4:
            name = input("enter the student name: ")
            department = input("enter the student department: ")
            age = input("enter the student age: ")
            email = input("enter the student email: ")

            data={
                "name":name,
                "department": department,
                "age": age,
                "email": email
            }

            response = requests.post("http://127.0.0.1:5000/students", json=data)
            print("status: ", response.status_code)
            print(response.json())

        case 5:
            id = int(input("enter the student id: "))
            name = input("enter the student name: ")
            department = input("enter the student department: ")
            age = input("enter the student age: ")
            email = input("enter the student email: ")

            data={
                    "name":name,
                    "department": department,
                    "age": age,
                    "email": email
                }
            response = requests.put(f"http://127.0.0.1:5000/students/{id}", json=data)
            print("status: ", response.status_code)
            print(response.json())

        case 6:
            id = int(input("enter the student id: "))
            data={
                "department": "eee"
            }

            response = requests.patch(f"http://127.0.0.1:5000/students/{id}", json=data)
            print("status: ", response.status_code)
            print(response.json())

        case 7:
            id = int(input("enter the student id: "))
            response = requests.delete(f"http://127.0.0.1:5000/students/{id}")
            print("status: ", response.status_code)
            print(response.json())

        case 8:
            print("exiting....")
            break                