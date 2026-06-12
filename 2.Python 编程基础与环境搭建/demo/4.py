# def introduce(name, age):
#     print(f"My name is {name}, I am {age} years old")


# introduce("Tom", 18)

# def add(a, b):
#     return a + b


# result = add(1, 2)
# print(result)

# def greet(name, language="python"):
#     return f"Hello {name}, welcome to {language}"


# print(greet("Tom"))
# print(greet("Jerry", "JavaScript"))





def create_user(name, age, city):
    return {
        "name": name,
        "age": age,
        "city": city,
    }


user = create_user(name="Tom", age=18, city="Shanghai")
print(user)
