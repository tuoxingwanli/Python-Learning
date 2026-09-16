config = {"host": "127.0.0.1"}

host = config["host"]
port = config.get("port", 8000)

print(host, port)

student = {"name": "小明", "score": 95}

for key in student:
    print(key)

for key, value in student.items():
    print(key, value)