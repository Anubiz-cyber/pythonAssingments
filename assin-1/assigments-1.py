print('task 1')
'''
1 a. declaring variable to string
'''
integer_var=5
float_var=5.6
string_var="hello"
bool_var=True
'''
1 b. check the varaibale type
'''
print(type(integer_var))
print(type(float_var))
print(type(string_var))
print(type(bool_var))
'''
2.
'''
print('task 2')
float_to_int=float(19.99)
int_to_str=str('50')
str_to_float=float('50')

print(float_to_int,type(float_to_int))
print(int_to_str,type(int_to_str))
print(str_to_float,type(str_to_float))

'''
3.
'''

first_name=input('enter first name :')
last_name=input('enter last name :')
print('Hello!,'+' '+first_name+' '+last_name)

'''
4.
'''
age=20
#print("you are "+age+"years old")=> wrong because an integer value is been concatenate using the + to a string value which gives a type error
#correction
print("you are ",age,"years old")

'''
5.
'''
words=input('enter a word :')
times=int(input('enter the number of time you wan to repeat it :'))
print(words*times)

'''
6.
'''
#a.print("hello=> C. SyntaxError
#b.int("abc")=>A.ValueError
#c."age"+10=>TypeError