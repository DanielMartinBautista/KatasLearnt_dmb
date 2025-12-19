""""
Desarrolla un programa en Python que permita registrar y gestionar las notas de
varios estudiantes. El sistema debe cumplir las siguientes funcionalidades básicas:
● Agregar estudiantes: El usuario podrá ingresar el nombre de un estudiante y sus
tres notas (valores entre 0 y 10).
● Quitar estudiantes: El usuario podrá eliminar un registro de un estudiante dado el
nombre.
● Mostrar estudiantes aprobados: Mostrar solo los estudiantes cuyo promedio sea
mayor o igual a 6.
● Buscar estudiante por nombre y mostrar su promedio.
● Mostrar todos los estudiantes con sus promedios.
● Salir del programa.
"""
#0 Bienvenida al programa
print("""

Con este programa usted podrá registrar y gestionar 3 notas de varios alumnos.""")
students_grades = []
#1 Variable en la que se sustenta el while
program = "on"
#1 función con while mientras program == "on": 
#1 while deja el programa evaluándose hasta que el usuario así lo indique cuando se le pregunte
while program == "on":
    print("""
            
            Este es el registro de alumnos en el momento actual:""")    
    def beautiful_dictionaries(students_grades):
        for dictionary in students_grades:
            print(dictionary.items())
    beautiful_dictionaries(students_grades)    
    
    #2 Se le dan todas las opciones de acciones al usuario
    all_options = '''
    Estas son todas las opciones disponibles:
    - Agregar alumnos: escriba la letra "a".
    - Eliminar el registro de un alumno: escriba la letra "x".
    - Mostrar los estudiantes aprobados cuyo promedio sea >= 6: escriba el número "6".
    - Buscar un alumno por nombre y mostrar su promedio: escriba la letra "f".
    - Mostrar todos los alumnos con sus promedios: escriba la letra "t".
    - Salir del programa: escriba la letra "n".
        '''
    
    write_one = "Elija una de las opciones mostradas, escribiendo su letra correspondiente: "
    def choose_one_of_all(write_one):
        print(all_options)
        your_choice = input(write_one)
        print(" ")
        incorrect_choice = 'Su respuesta: ' + your_choice + ' no es válida.'+ all_options
        while your_choice != "a" and your_choice != "x" and your_choice != "6" and your_choice != "f" and your_choice != "t" and your_choice != "n":
            print(incorrect_choice)
            your_choice = input(write_one)
            print(your_choice + " estoy aqui")
        if your_choice == "a":
            result = "a"
        elif your_choice == "x":
            result = "x"
        elif your_choice == "6":
            result = "6"
        elif your_choice == "f":
            result = "f"
        elif your_choice == "t":
            result = "t"
        elif your_choice == "n":
            result = "off"    
        return result
    result = choose_one_of_all(write_one)
        
    #3 Salir del programa
    if result == "off":
        print('Su respuesta fue: "n", salir del programa') 
        program = "off"
        break
    print('Su respuesta fue: ' + result)

    #4 El usuario agrega alumnos
    if result == "a":
        name = input("Por favor, escriba el nombre y apellidos del alumno (use solo letras y espacios): ")
        #4A controlar el nombre y apellidos del alumno
        def correct_name(name):
            abc = "abcdefghijklmnñopqrstuvwxyz ABCDEFGHIJKLMNÑOPQRSTUVWXYZáéíóúÁÉÍÓÚÀÈÌÒÙàèìòù"
            name_ok = name
            def only_this_characters(string):
                result = False
                for element in string:
                    if not (element in abc):
                        result = True
                        break
                return result    
            if name_ok == "":
                name_ok = name_ok + "cadena-vacia"
            while only_this_characters(name_ok):
                print("Nombre incorrecto. Use solo letras y espacios.")
                name_ok = input("Por favor, escriba el nombre y apellidos del alumno: ")
            return name_ok
        name_ok = correct_name(name)
        grade_1 = input("Escriba el valor de la primera nota del alumno (debe ser entre 0 y 10): ")
        #4B Se controla que el valor introducido sea un nº entre el 0 y el 10.
        incorrect_grade = "No ha escrito un valor de nota entre el 0 y el 10."
        incorrect_grade_1 = "Por favor, escriba el valor de su primera nota (debe ser entre 0 y 10): "
        #4B2 Se crea una función que devuelve True si una cadena tiene una longitud igual a 2 y si tanto 
        # su posición 0 es igual a "1" como si su posición 1 es igual a "0". Si la negamos con not delante, 
        # todo lo que no sea una cadena de longitud 2 y que la cadena específica sea "10" se evaluará a True. 
        def str_is_10(string):
            return len(string) == 2 and string[0] == "1" and string[1] == "0"
        #4B3 Se crea otra función que devuelve True si la longitud de la cadena es 1 y, además, la 
        # cadena está en "0123456789". Si se niega el resultado de esta función, poniendo
        # un not delante, devolverá True con todo lo que no sea una cadena incluida en esos números.
        def one_character_is_number(string):
            return len(string) == 1 and string in "0123456789"
        #4B4 Se crea una tercera función que llama a las funciones anteriores para controlar que la cadena introducida 
        # sea un número entre el 0 y 10, dando la posibilidad de corregirlo al usuario si introdujo una cadena que no 
        # cumple esto, de manera que hasta que la cadena no sea correcta no se prosigue con el resto del programa.
        def correct_grade(grade, incorrect_grade_1):
            while (not str_is_10(grade)) and (not one_character_is_number(grade)):
            # mientras la cadena introducida no esté en "0123456789" o sea "10" estará en el bucle while  
                print(incorrect_grade)
                grade= input(incorrect_grade_1)
            return grade
        #4B5 Se llama a la función que incluye el while para generar ese bucle en caso de ser necesario. Si se activa el bucle 
        # while, se deja asignado el último valor evaluado a la variable grade_1.
        grade_1 = correct_grade(grade_1, incorrect_grade_1)
        #4C El usuario ingresa su segunda nota y se controla el valor introducido con los pasos y funciones ya usados en el control
        # de la primera nota. 
        grade_2 = input("Escriba el valor de su segunda nota (debe ser entre 0 y 10): ")
        incorrect_grade_2 = "Por favor, escriba el valor de su segunda nota (debe ser entre 0 y 10): "
        grade_2 = correct_grade(grade_2, incorrect_grade_2)
        #4D El usuario ingresa su tercera nota y se controla el valor introducido con los pasos y funciones ya usados en el control
        # de la primera nota. 
        grade_3 = input("Escriba el valor de su tercera nota (debe ser entre 0 y 10): ")
        incorrect_grade_3 = "Por favor, escriba el valor de su tercera nota (debe ser entre 0 y 10): "
        grade_3 = correct_grade(grade_3, incorrect_grade_3)

        #4E Se genera el registro del alumno dentro de una lista de diccionarios.
        one_student_grades = {}
        def register(name_ok, grade_1, grade_2, grade_3):
            one_student_grades.update({'Alumno': name_ok})
            one_student_grades.update({'Notas': [grade_1, grade_2, grade_3]})
            return one_student_grades
        one_student_grades = register(name_ok, grade_1, grade_2, grade_3)
        students_grades.append(one_student_grades)
    
    #5 Eliminar un registro dado el nombre del alumno
    if result == "x":
        erase = input("¿Quiere borrar el registro de un estudiante: s / n? ")
        def take_registration_off(erase, students_grades):
            while erase != "n" and erase != "s":
                print('Respuesta no válida. Responda con la letra "s" si quiere eliminar un registro o "n" si no quiere hacerlo')
                erase = input("¿Quiere borrar el registro de un estudiante: s / n? ")
            if erase == "s":
                erase_student = input("Escriba el nombre y apellidos del estudiante del que quiere borrar el registro: ")
                for dictionary in students_grades:
                    if dictionary.get('Alumno') == erase_student:
                        dictionary.pop('Alumno')
                        dictionary.pop('Notas')
                        print("Borrado el registro del alumno: " + erase_student)
                cont = -1
                for dictionary in range(0, len(students_grades)):
                    if students_grades[dictionary] == {}:
                        cont =  cont + 1
                        break
                    else:
                        cont = cont + 1
                return cont
        cont = take_registration_off(erase, students_grades)

        #5B Al borrar un registro entero queda un diccionario vacío, lo quitamos en este punto. 
        def take_brace_off(students_grades, cont):
            students_grades_not_braces = []
            for index, item in enumerate(students_grades):
                if index == cont: 
                    students_grades_not_braces = students_grades_not_braces
                else:
                    students_grades_not_braces.append(item)
            return students_grades_not_braces

        students_grades_not_braces = take_brace_off(students_grades, cont)
        students_grades = students_grades_not_braces

    #6 Mostrar los alumnos con un promedio >= 6 dentro de una lista de diccionarios
    if result == "6":
        def average_greater_than_x(string_list, x):
            """
            Recibe una lista de strings de números y x (número entero) y devuelve True 
            si el promedio es mayor o igual que x)
            """
            sum = 0
            end = False
            for string in string_list:
                sum = sum + int(string) 
            if sum / len(string_list) >= x:
                end = True
            return end
        def average_at_least_list(dictionary_list, x):
            students_grades_more_5 = []
            for dictionary in dictionary_list:
                if average_greater_than_x(dictionary.get('Notas'), x):
                    students_grades_more_5.append(dictionary)
            return students_grades_more_5
        students_grades_more_5 = average_at_least_list(students_grades, 6)
        print("Estos son los alumnos con un promedio >= 6: ")
        print(students_grades_more_5)
        
    #7 Buscar alumno por nombre y mostrar su promedio.
    if result == "f":
        one_name = input("Por favor, escriba el nombre y apellidos del alumno que busca: ")
        def average_one_student(students_grades, one_name):
            average_student = 0
            lenght = 0
            for dictionary in students_grades:
                grades_this_one = []
                sum_student = 0
                if dictionary.get('Alumno') == one_name:
                    grades_this_one = dictionary.get('Notas')
                    lenght = lenght + len(grades_this_one)
                    for string in grades_this_one:
                        sum_student = sum_student + int(string)
                    average_student = average_student + (sum_student / lenght)
            if lenght >0:
                average_student = average_student
            else:
                average_student = None
            return average_student
        average_student = average_one_student(students_grades, one_name)
        if average_student == None:
            no_name = f"No hay ningún nombre: {one_name}, registrado como alumno."
            print(no_name)
        elif average_student != None:
            print(f"Nombre del alumno buscado: {one_name}, su promedio es: {average_student}")

    #8 Mostrar todos los estudiantes con sus promedios.
    if result == "t":
        def all_students_with_average(students_grades):
            for dictionary in students_grades:
                grades_this_one = dictionary.get('Notas')
                sum_student = 0
                for string in grades_this_one:
                    sum_student = sum_student + int(string)
                average_student = sum_student / len(grades_this_one)
                print(f"Alumno: {dictionary.get('Alumno')}, su promedio es: {average_student}")
            return "Se acaban de mostrar arriba todos los estudiantes que hay registrados con sus promedios"
        all_averages = all_students_with_average(students_grades)