# ===============================
# SIMULADOR MATRÍCULA UNAD
# Curso: Estructura de Datos
# Estudiante: Yurelis Aragon Oquendo
# ===============================

print("===================================")
print("Estudiante: Yurelis Aragon Oquendo")
print("Aplicación: Simulador Matrícula")
print("Curso: Estructura de Datos")
print("===================================")

password = input("Ingrese la contraseña de acceso: ")
if password == "2046":
   print("\nAcceso permitido\n")
   identificacion = input("Ingrese su número de identificación: ")
   nombre = input("Ingrese su nombre completo: ")
   creditos = int(input("Ingrese cantidad de créditos (1-21): "))
   estrato = int(input("Ingrese su esstrato (1-6): "))
   genero = input("Ingrese su género: ")
   certificado = input("¿Tiene certificado electoral? (Si/No): ")

   # Valor por crédito
   valor_credito = 159000
   valor_base = creditos * valor_credito


   # Descuento por estrato
   if estrato in [1, 2]:
       descuento_estrato = 0.15
   elif estrato in [3, 4]:
       descuento_estrato = 0.10
   elif estrato in [5, 6]:
       descuento_estrato = 0.05
   else:
       descuento_estrato = 0


   # Descuento por certificado electoral
   if certificado.lower() == "si":
       descuento_certificado = 0.10
   else:
       descuento_certificado = 0


   # Cálculos
   descuento_total = valor_base * (descuento_estrato + descuento_certificado)
   valor_final = valor_base - descuento_total


   print("\n===== RESULTADO =====")
   print("Identificación:", identificacion)
   print("Nombre:", nombre)
   print("Género:", genero)
   print("Créditos matriculados:", creditos)
   print("Estrato:", estrato)
   print("Certificado electoral:", certificado)
   print("Valor base matrícula: $", valor_base)
   print("Descuento aplicado: $", descuento_total)
   print("Valor final a pagar: $", valor_final)
   print("\n\nYurelis Aragon Oquendo - UNAD")


else:
   print("Contraseña incorrecta. Acceso denegado.")