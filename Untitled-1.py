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

# 21
my_string = "Hello World"
print(my_string.lower())
print(my_string.upper())
print(my_string[6:])

# 22
my_string = "racecar"
print(my_string[0:4])
print(my_string[2:5])
if my_string[0:] == my_string[::-1]:
    print("palindrome")
else:
    print("No")
    
# 23
a = ["apple", "banana", "cherry", "mango", "orange"]
for i in a:
    print(i)
    break
print(a[3:5])
print(a + ["grapes"])

# 24
a = list(range(1,11))
print(a)
print(a[1::2])
print(a[2::3])

# 25
a = ["red", "blue", "green"]
a.insert(1, "yellow")
print(a)
a.remove("yellow")
print(a)

# 26
a = [10, 20, 30, 40, 50]
a[1] = 25
print(a)
b = sum(a)
print(b)
total = 0
for i in a:
    total += i
print(total)
print(max(a), min(a))

# 27
a = [1, 5, 3, 8, 7]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
print(len(a))

# 28
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple[2]) 
print(my_tuple[0:3])
if 4 in my_tuple :
    print("yes")

# 29
months = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN")
print(len(months))
print(months[5])
print(months[0:4])
print(months.index("MAR"))

# 30
a = (10, 20, 10, 30, 10, 40)
print(a.count(10))
print(a.index(30))

# 31
a = [10, 20, 10, 30, 10, 40]
a = tuple(a)
print(a)
print(list(a))

# 32
student = ("Alice", 21, "computer science")
name = student[0]
age = student[1]
department = student[2]
print(name)
print(age)
print(department)
# print(student[0])
# print(student[1])
# print(student[2])

