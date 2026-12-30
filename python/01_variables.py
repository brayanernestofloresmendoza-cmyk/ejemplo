# variables

my_string_variable = 'My string variable'
print(my_string_variable)

my_int_variable = 5
print(my_int_variable)

my_int_to_str_variable = str (my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = False
print(my_bool_variable)

#concatenacion de variables
print(my_string_variable, my_bool_variable, my_bool_variable)

# funciones del sistema
print(len(my_string_variable))

# variables en una sola linea

name, surname, alias, age = "brais", "moure", "muredev", 35
print("me llamo :", name, surname,"mi edad es :", age,"mi alias es :", alias)

# inputs
'''
first_name = input("cual es tu nombre:")
age = input("cuantos anos tienes:")

print(name)
print(age)
'''
# cambiamos suy tipo

name = 35
age = 'brais'
print(name)
print(age)

# forzamos el tipo?

address: str = 'mi direccion'
address: int = 32
address = True
address = 5
address = 1.2
print(address)
print(type(address))











