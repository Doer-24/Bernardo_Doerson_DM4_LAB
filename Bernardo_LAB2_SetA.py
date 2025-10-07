print("Slicing & Methods")
full_name = input("Enter your full name (first and last): ".strip())

parts = full_name.split()

first_name = parts[0].strip().capitalize()
last_name = parts[1].strip().capitalize() if len(parts)>1 else ''

print("first name: ", first_name)
print("last name: ", last_name)

print("\n Formatting")

date_stamp = "20241006"

file_name = f"{first_name.lower()}_{last_name.lower()}_report_{date_stamp}.txt"
print("Gernerated File Name:", file_name)

print("\n Validation & Search")

def is_valid_password(password):
    has_digit = any(char.isdigit() for char in password)
    return len(password)>=8 and has_digit

print(is_valid_password("password123"))
print(is_valid_password("short24"))

print("\n Complex Manipulation")

def reverse_words(sentence):
    words = sentence.strip().split()
    reverse_sentence = ''.join(reversed(words))
    return reverse_sentence

print(reverse_words("Python is Fun "))

#D☼