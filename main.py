# Enunciado guía: hacer un script que procese notas de alumnos dadas en un CSV.
# Que indique el promedio de notas, y maneje errores como archivo no encontrado,
# notas fuera de rango, datos no numéricos.
# Finalmente, debe generar un reporte simple en un archivo de texto.

from excepciones import *
import csv

# Variables iniciales
nombre_archivo = "notas.csv"
archivo_salida = "reporte.txt"
suma_total = 0
cantidad_notas = 0

print(f"--- Iniciando procesamiento de {nombre_archivo} ---")

def nota_fuera_de_rango(nota):
    if nota not in (1,2,3,4,5,6,7,8,9,10):
        raise RangoInvalidoError(f"La nota {nota} está fuera del rango permitido (1-10).")

def nota_numerica(nota):
    #if not nota.isdigit():
    for caracter in nota:
        if caracter not in '0123456789':
            raise NotaInvalidaError(f"'{nota}' no es un número.")


with open(archivo_salida, mode='w', encoding='utf-8') as reporte:
    try:
        with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)

            next(lector)

            for fila in lector:
                nombre = fila[0]
                nota_texto = fila[1]
    
                try:
                    nota_numerica(nota_texto)
    
                    nota = int(nota_texto)
    
                    nota_fuera_de_rango(nota)
    
                    suma_total += nota
                    cantidad_notas += 1
                    reporte.write(f"Procesado: {nombre} | Nota: {nota}\n")

                except NotaInvalidaError as e:
                    reporte.write(f"Error en alumno {nombre}: {e}\n")
                except RangoInvalidoError as e:
                    reporte.write(f"Error en alumno {nombre}: {e}\n")

        if cantidad_notas > 0:
            promedio = suma_total / cantidad_notas
            reporte.write(f"El promedio del curso es: {promedio:.2f}")
        else:
            reporte.write("\nNo se pudieron procesar notas válidas.")
    
    except FileNotFoundError:
        reporte.write(f"Error: El archivo '{nombre_archivo}' no existe.\n")
    except Exception as e:
        reporte.write(f"Error genérico: {e}\n")