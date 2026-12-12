print("=====Personal Profile & Interest Analyzer=====")

name = input("enter your name:")
age = int(input("enter your age:"))
city = input("enter your ciry:")
subject = input("enter your favourite subject:")

hobbies = input("enter your hobbies(comma separated):")
hobbies = hobbies. split(",")

details = {
    "name": name,
    "age": age,
    "city": city,
    "subject": subject,
    "hobbies": hobbies
}

if age >= 18:
    status= "adult"
else:
    status = "minor"    

print("\n=====Personal Profile=====")
print(details)
print("status:",status) # first task is completed 
