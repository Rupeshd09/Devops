# Sample Python Program

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print ("Change after commit")
print("\nHello,", name)
print("Your age is:", age)

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# Function to calculate square
def square(number):
    return number * number

num = int(input("\nEnter a number: "))
print("Square:", square(num))

# Loop example
print("\nNumbers from 1 to 5:")
for i in range(1, 6):
    print(i)