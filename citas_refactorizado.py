from dataclasses import dataclass

PRECIOS = {"Cardiologia": 150.0, "Pediatria": 90.0, "Dermatologia": 110.0}
FACTOR_CON_SEGURO = 0.20  # paga 20% (80% de descuento)

@dataclass
class Cita:
    id: str
    paciente: str
    especialidad: str
    tiene_seguro: bool

def calcular_costo(precio_base, tiene_seguro):
    return precio_base * FACTOR_CON_SEGURO if tiene_seguro else precio_base

def registrar_cita(citas, paciente, especialidad, tiene_seguro):
    cita = Cita(f"CITA-{len(citas) + 1}", paciente, especialidad, tiene_seguro)
    citas.append(cita)
    return cita

def imprimir_comprobante(cita, precio_base, costo_final):
    print("=== COMPROBANTE DE CITA ===")
    print(f"ID: {cita.id}")
    print(f"Paciente: {cita.paciente}")
    print(f"Especialidad: {cita.especialidad}")
    print(f"Costo Base: S/. {precio_base:.2f}")
    print(f"Total a Pagar: S/. {costo_final:.2f}")
    print("---------------------------\n")

def procesar_cita(citas, paciente, especialidad, seguro):
    if especialidad not in PRECIOS:
        print(f"Error: Especialidad {especialidad} no disponible.\n")
        return
    precio_base = PRECIOS[especialidad]
    cita = registrar_cita(citas, paciente, especialidad, seguro == "S")
    costo_final = calcular_costo(precio_base, cita.tiene_seguro)
    imprimir_comprobante(cita, precio_base, costo_final)

lista_citas = []
procesar_cita(lista_citas, "Juan Perez", "Cardiologia", "S")
procesar_cita(lista_citas, "Maria Lopez", "Pediatria", "N")
procesar_cita(lista_citas, "Luis Gomez", "Oftalmologia", "N")  # Error

# Rama pruebas