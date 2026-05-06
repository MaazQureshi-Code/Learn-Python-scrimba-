import random
for i in range(5):
    print(random.random())


for i in range(5):
    print(random.randrange(2,100,2))
    
friends_list =  ['John', 'Eric', 'Michael', 'Terry', 'Graham']
print(random.choice(friends_list))



smallcaps = 'abcdefghijklmnopqrstuvwxyz'
largecaps = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
digits = '0123456789'
letters_numbers = string.ascii_letters + string.digits
word = ''
for i in range(7):
    word = word + random.choice(letters_numbers)
    
print(wo)
