# problema 5: Horas trabajadas por empleados

def calcular_total(fila):
    return sum(fila[1:])

def clasificar_horas(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

empleados = ["Ana", "Carlos", "Marta", "José"]

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

registro = []

for empleado in empleados:
    print("\nEmpleado", empleado)
    fila = [empleado]


    for dia in dias:
        cantidad = float(input("Horas del " + dia + ":" ))
        fila.append(cantidad)

    registro.append(fila)

print("\nRESULTADOS SEMANALES")

for fila in registro:
    total = calcular_total(fila)
    clasificacion = clasificar_horas(total)

    print(fila[0], ":", total, "horas -", clasificacion)

