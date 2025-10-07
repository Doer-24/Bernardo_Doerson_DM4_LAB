print("Basic Function")

def calculate_area(length, width):
    return length * width
print(calculate_area(7,5))

print("\nDefault Parameter")

def greet_user (name, greeting ="hello"):
    return f"{greeting}, {name}"

print(greet_user("DOERSON"))
print(greet_user("Doerson", greeting="hi"))

print("\n*args Practice")

def find_max(*args):
    if not args:
        return None
    
    max_value = args[0]
    for num in args[1:]:
        max_value = num
    return max_value

print(find_max(99,80,0,1,6,5,8,100,101))
print(find_max())

print("**kwargs Practice")

def create_user_profile(first_name, last_name, **kwargs):
    profile = {'first_name': first_name,
    'last_name': last_name}

    profile.update(kwargs)
    return profile

print(create_user_profile("Doerson", "Bernardo", age=19, city="Cauayan", role = "AI Engineer"))

#D☼