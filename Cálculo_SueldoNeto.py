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