#Constantes a Utilizar (1er y 2do Requerimiento de la tarea)
TSS = 0.0591 #Seguridad Social 5.91%
ISR = 0.25 #Impuesto sobre la Renta 25%

#Funciones a Usar (3er requerimiento de la tarea)
def convertir_decimal(porcentaje):
    conversion_decimal = porcentaje / 100
    return conversion_decimal

def calcular_tss(sueldo_bruto):
    descuento_tss = sueldo_bruto * TSS
    return descuento_tss

def calcular_isr(sueldo_bruto):
    descuento_isr = sueldo_bruto * ISR
    return descuento_isr

def calcular_sueldo_neto(sueldo_bruto, descuento_tss, descuento_isr, otros_descuentos):
    sueldo_neto = sueldo_bruto - descuento_tss - descuento_isr - otros_descuentos
    return sueldo_neto

#Programa Principal - Interacción con el Usuario (4to requerimiento de la tarea)
print("•┈••✦ The Ordinary Family - Sistema de Cálculo de Sueldo Neto en la Empresa ✦••┈•")
print("Hola Trabajador/a, para iniciar necesitamos que ingreses los siguientes datos...")
print("")

print(" ∘₊✧─ Contesta las siguientes preguntas ─✧₊∘")
#Obtener el sueldo bruto del empleado
sueldo_bruto = float(input("Primero, ingrese su sueldo bruto: "))
if sueldo_bruto <= 0:
    print("Asegúrese de ingresar datos ingresados sean válidos (distintos y mayores a 0)")
print("")

#Determinar bonificación correspondiente
fecha_ingreso = float(input("Dígame, ¿Cuántos años usted lleva en la empresa? "))
if fecha_ingreso < 5:
    bonificacion_porcentaje = 0.25 #25% de bonificación
elif fecha_ingreso >= 5:
    bonificacion_porcentaje = 0.50 #50% de bonificación
print("")

#Obtener el los descuentos extras a considerar del empleado (si aplica)
respuesta_descuentos = input("Ahora díganos, ¿Desea aplicar otros descuentos al cálculo? (si/no): ")
if respuesta_descuentos == "si":
    porcentaje_descuento = float(input("Perfecto, ingrese los descuentos que desea que sean cáculados en este proceso (%): "))
    descuento_decimal = convertir_decimal(porcentaje_descuento)
    otros_descuentos = sueldo_bruto * descuento_decimal
else: otros_descuentos = 0
print("")

#Preguntar si desea calcular el doble sueldo (solo informativo)
respuesta_doblesueldo = doble_sueldo = input("Ahora, ¿Quiere que se vea el doble sueldo en estos cálculos? (si/no): ")
if respuesta_doblesueldo == "si":
    doble_sueldo = sueldo_bruto * 2
else: doble_sueldo = None
print("")

#Cálculos - Llamada de Funciones
descuento_tss = calcular_tss(sueldo_bruto)
descuento_isr = calcular_isr(sueldo_bruto)
sueldo_neto = calcular_sueldo_neto(sueldo_bruto, descuento_tss, descuento_isr, otros_descuentos)

bonificacion = sueldo_bruto * bonificacion_porcentaje
sueldo_neto_final = sueldo_neto + bonificacion

#Resultados Finales de los Cálculos
print("═══════ ⋆Resultados⋆ ═══════")
print("Sueldo bruto:", sueldo_bruto)
print("Descuento del Seguridad Social (TSS)", descuento_tss)
print("Descuento Impuesto sobre Renta (ISR):", descuento_isr)
print("Otros descuentos:", otros_descuentos)
print("Bonificación:", bonificacion_porcentaje)
print("")

print("Sueldo neto antes de la bonificación aplicada: ", sueldo_neto)
print("Bonificación aplicada:", bonificacion)
if doble_sueldo:
    print("Doble sueldo estimado:", doble_sueldo)
print("")

print("︵‿︵‿୨Sueldo Neto Final (Bonificación Aplicada)୧‿︵‿︵")
print("Resultado: ", sueldo_neto_final)
