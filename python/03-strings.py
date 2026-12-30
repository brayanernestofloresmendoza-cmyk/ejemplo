### strings ###

my_string = 'mi string'
my_other_string = 'mi string'

print(len(my_string))
print(len(my_other_string))

print(my_string + " " + my_other_string)

my_new_line_string = 'este es un string\ncon salto de linea'
print(my_new_line_string)

my_tab_string = '\teste es un string\n escapado'
print(my_tab_string)

my_scape_string = '\\teste es un string\\n escapado'
print(my_scape_string)

# formateo

name, surname, age = 'brais', 'moure', 35

print('mi nombre es {} {} y mi edad es {}'. format(name, surname, age ))
print('mi nombre es %s %s y mi edad es %d'%(name, surname, age ))
print('mi nombre es '' + name + '' + surname + '' y mi edad es '' + str (age)')
print(f'mi nombre es {name} {surname} y mi edad es {age}')

# desenpaqueado de caracteres

language = 'python'
a, b, c, d, e, f = language
print(a)
print(e)

 # division

language_slice = language[1:3]
print(language_slice)

language_slice = language[1:]
print(language_slice)

language_slice = language[-2]
print(language_slice)

language_slice = language[0:6:2]
print(language_slice)

# reverse 

reversed_language = language[::-1]
print(reversed_language)

#funciones 

print(language.capitalize())
print(language.upper('t'))
print(language.count())
print(language.isnumeric())








