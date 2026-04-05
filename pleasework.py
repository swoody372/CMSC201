print('hello there python')

print(5)
print('your mom')

does = 'this'
print(f'what the f do {does}')

t_string = 'yo he got a haircut'
print(t_string)


"""conditions are statements that allow the program to branch/make decisions
use if statements 
the condition evaluates to true or false
the colon is syntactic
word syntax- structural rules of a language
if [a condition/an expression] :
    [the next line code must be tabbed]
    [more code must also be tabbed]


"""

x = int(input('Tell me an int: '))
if x > 0:
    print(f'{x} is positive')

    print('does this code run? yes it isn\'t negative')

else:
    print('nah')


"""Escape sequences you have to know 
\n = newline
\r = carriage return
\t = tab
\' = apostrophe or single quote or tick mark
\" = double quote

don't need to know these two tho
\v = vertical tab, not really used anymore
\a = computer beep   """

print('hi\nbye')
print('a\tb\thello\tc\twhatever')
print('\\\\\\neighbor')


# hello is typed goes back to start, then something gets typed over it
print('hello\rsomething')
# every character in windows is actually \r\n

# back to if statements DON'T FORGET COLONS


the_word = input('Tell me a word: ')
if the_word == 'chicken':
    print('the word is apparently chicken.1 ')

# ASCII is case sensitive
# A = 65, a = 97

if the_word.lower() == 'chicken':
    print('The word is apparently chicken.2')

""" 
 3 logical quantifiers in python
 and 
 A and B = True if both A and B are true
 or 
 not
 """
x = int(input('tell me x '))
y = int(input('tell me y: '))

if x > 5 or y > 2:
    print('some of the numbers are big enough')
else:
    print('something wasn\'t the right size')

    # look at his truth tables

if not(x > 15):
    print('when exactly does this print')

""" equal vs not equal 
x=y means I want to take the value of y and assign it to x
x==y are the two equal? good comparison operator
"""

if x == y:
    print('they are equal. ')
else:
    print('they are not equal. ')

password = 'password1'
user_pw = input('what is your password? ')
if password == user_pw:
    print('you have logged in ')
else:
    print('Access Denied')

"""now lets talk about else if 
first condition is always if but what if that is false?
can add more conditions as we go
must use elif in python 
elif is a contraction of else if cant use them separately 

"""

user_option = int(input('tell number between 1 and 5 '))

if user_option == 1:
    print('you wanna save the game')
elif user_option == 2:
    print('you wanna save')
elif user_option == 3:
    print('im tired')
elif user_option == 4:
    print('cry')
elif user_option == 5:
    print('done')
else:
    print('you didn\'t pick an option in the menu')


