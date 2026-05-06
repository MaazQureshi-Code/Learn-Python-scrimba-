# it is signal line function we can use in python 
print("Lambda functions")
def sqaure():
    return x*X
square1 = lambda x : x*x
even = lambda x : True if x > y else False
def name_and_alias(name,alias):
    return name.strip().title() + ':' + alias.strip().title()
print(name_and_alias(' john  ClEEse  ','HECKLER'))
# we can write this as lambda
name = lambda name , alias: name.strip().title() + ":" + alias.strip().title()


# sorted by the first name
monty_python = ['John Marwood Cleese','Eric Idle','Michael Edward Palin','Terrence Vance Gilliam','Terry Graham Perry Jones', 'Graham Arthur Chapman']

monty_python.sort(key = lambda name:name.split(' '))
# last name 
monty_python.sort(key = lambda name:name.split(' ')[-1])
print(monty_python)

