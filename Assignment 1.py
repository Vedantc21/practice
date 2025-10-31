# 15
email = "jane.doe@example.com"
print(email[0:8])
print(email[9:])
print(email.replace("example.com", "mycompany.com"))

# 16
my_string = "Python is fun"
print("is"in my_string)
print("Java" not in my_string)
my_string = my_string.split()
print(my_string)

# 17
my_string = "programming is fun"
print(my_string.replace("fun", "awesome"))
print(my_string.split())
my_string = my_string.split()
print(" ".join(my_string))

# 18
my_string = "This is a test sentence"
print(my_string.count("e"))
print(my_string.find("test"))
print(my_string.replace("test", "example"))

# 19
my_string = "python"
print(my_string[0:3][::-1])
print(my_string[4:6][::-1])
print("-".join(my_string))

# 20
my_string = "Python is a popular programming language"
print(my_string.title())
print(my_string.split())
print(my_string.replace("Python", "Java"))
