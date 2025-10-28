# Assignment No 2
# Basic INPUT TASK

name = input("Enter your name :")
age = int(input("Enter your age :"))
print("Hello! " + name +" you are " + str(age) + " years old.")


#  favourite Book

Book = input("Enter your favourite book :")
print(Book.upper())
print(Book.lower())
print(len(Book))

# Medium level Task

def greetuser(username):
    print(" Hey " + username + " Welcome to our site. ")
username = input('Enter your name: ')
greetuser(username)

# sentences from user

sen = input("Enter any sentence: ")
print(len(sen))
print(sen.upper)
print(sen[0])
print(sen[-1])
