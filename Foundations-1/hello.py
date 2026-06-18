print("hello world!")
# Un efecto secundario o side effect es el resultado de la ejecucion de una funcion, en este caso print
# Imaginemos que quito el parentesis del final de la funcion:
# print ("hello world!" -> No funcionara por que el interprete se pregunta, ¿Donde estan los argumentos?.
# Soltara un syntax error


# You should not use software such Microsoft Word or Google Docs, we don't really care about wether our code is beauty o not.
# Use code editors or IDEs.

#print("What's your name?")
# If I read the documentation it takes an argument, it gives you the question, no other print needed for that purpose.


name = input("What's your name?")
print("Welcome back, name")

# In many programming languages the equal sign (=) is more a assignment more than an equal.
# A valuable can store data, a value, depending the programming language you might need to type the data type such boolean, int, long...

# It's not going to show the actual name, it's just about to print "name".

# I'm not using quotes now, I'm just avoiding using a String.
print(name)

# Comments in Python, not similar to Java neither to PHP.

# Using the hashtag (#) character we can write single line comments, the computer it's going to ignore them

# It's a good practice to first think about what we really want to do, instead of directly starting to build and ship ex:

# Ask the user for their name

# Return name

# It makes programming something easier (Java without this are a complete mess)

# According to the Python documentation input() receives and String.

# If you want to have big comment section you should use """"

print("Hello, " + name)

# I'm concat name to the previous string with the (+) operator

# We can use commas to use more arguments:

print ("Hello, ", name)

# In Python str is the String we commonly know in Java or C#

# Parameters and arguments behave the same but theoritically they are different.

# In docs.python we can see that print function by dafult new line at the end.

# This avoid the /n thanks to using this parameter
print("hello,", end="You can change this to whataver you want this function to show at the end")
print(name)

print("hello," , name, sep="Here for example by default there is a blank space but you can change this")

# All these things are positional parameters.

print('Hello, "Friend"')

# That's a way to use "" inside "" quotes.

print("hello, \"friend\"")

# This is another valid way to do that by escape

print(f"hello, {name}")

# Tells python to format things in a special way, 
# It works like this print(f""My name is {Thomas}")



