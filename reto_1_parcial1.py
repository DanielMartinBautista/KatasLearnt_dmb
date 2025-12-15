""""
Programa que registra y gestiona 3 notas (valores entre 0 y 10) de varios estudiantes

"""

name = input("Por favor, escriba su nombre y apellidos: ")
grade_1 = input("Escriba el valor de su primera nota (debe ser entre 0 y 10): ")
incorrect_grade = "No ha escrito un valor de nota entre el 0 y el 10."
incorrect_grade_1 = "Por favor, escriba el valor de su primera nota (debe ser entre 0 y 10): "
def str_is_10(string):
    return len(string) == 2 and string[0] == "1" and string[1] == "0"
def one_character_is_number(string):
    return len(string) == 1 and string in "0123456789"
def correct_grade(grade, incorrect_grade_1):
    while (not str_is_10(grade)) and (not one_character_is_number(grade)):
        print(incorrect_grade)
        grade= input(incorrect_grade_1)
    return grade
grade_1 = correct_grade(grade_1, incorrect_grade_1)
grade_2 = input("Escriba el valor de su segunda nota (debe ser entre 0 y 10): ")
incorrect_grade_2 = "Por favor, escriba el valor de su segunda nota (debe ser entre 0 y 10): "
grade_2 = correct_grade(grade_2, incorrect_grade_2)
grade_3 = input("Escriba el valor de su tercera nota (debe ser entre 0 y 10): ")
incorrect_grade_3 = "Por favor, escriba el valor de su tercera nota (debe ser entre 0 y 10): "
grade_3 = correct_grade(grade_3, incorrect_grade_3)


#6 Se genera el registro del alumno dentro de una lista de diccionarios.
students_grades = []
one_student_grades = {}

def register(name, grade_1, grade_2, grade_3):
    one_student_grades.update({'Alumno': name})
    one_student_grades.update({'Notas': [grade_1, grade_2, grade_3]})
    students_grades.append(one_student_grades)
    return students_grades

register(name, grade_1, grade_2, grade_3)

print("Este es el registro de alumnos en el momento actual:")
print(students_grades)

#7 ¡¡NO ESTÁ RESUELTO AÚN, PENDIENTE DE COMPLETAR!! El usuario puede elegir eliminar un registro de un estudiante dado el nombre
erase = input("¿Quiere borrar el registro de un estudiante: s / n? ")
def take_registration_off(erase):
    while erase != "n" and erase != "s":
        print('Respuesta no válida. Responda con la letra "s" si quiere eliminar un registro o "n" si no quiere hacerlo')
        erase = input("¿Quiere borrar el registro de un estudiante: s / n? ")
    if erase == "s":
    #borrar registro
        erase_student = input("Escriba el nombre y apellidos del estudiante del que quiere borrar el registro: ")
        for dictionary in students_grades:
            for key, value in dictionary.items():
                if value == erase_student:
                    dictionary.pop('Alumno')
                    dictionary.pop('Notas')
                    result = "Borrado el registro del alumno: " + erase_student
        return result

print(take_registration_off(erase))  
print(students_grades)