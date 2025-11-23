# --- ESTRUCTURA DE DATOS: DICCIONARIO con LISTAS (clave=nombre, valor=lista de notas) ---
estudiantes = {} 
opcion = 0

while opcion != 4:
    print("\n--- 🎓 Menú de Opciones ---")
    print("1. Registrar Estudiante")
    print("2. Registrar Notas")
    print("3. Mostrar Promedio")
    print("4. Salir del programa")
    print("--------------------------")

    try:
        opcion = input("Ingresa tu opción: ")
        opcion = int(opcion)
    except ValueError:
        print(" Error: Por favor, ingresa un número válido para la opción.")
        continue

    # --- Opción 1: Registrar Estudiante ---
    if opcion == 1:
        print("\n**Registrando estudiante...**")
        nombre = input("Ingresa el nombre del estudiante: ").strip().title()
        
        if nombre in estudiantes:
            print(f" El estudiante '{nombre}' ya está registrado.")
        else:
            # Se inicializa la lista de notas vacía para el estudiante
            estudiantes[nombre] = []
            print(f"Estudiante '{nombre}' registrado con éxito.")

    # --- Opción 2: Registrar Notas (Usando Listas) ---
    elif opcion == 2:
        print("\n**Registrando notas...**")
        if not estudiantes:
           print("Aun no hay estudiantes registrados, usa la opcion 1:")
           continue

        nombre = input("Ingresa el nombre del estudiante al que le quieres registrar notas: ").strip().title()
        
        if nombre not in estudiantes:
            print(f"⚠️ El estudiante '{nombre}' no se encuentra registrado.")
        else:
            print(f"\n--- Ingresando notas para {nombre} ---")
            while True:
                try:
                    nota_input = input("Ingresa una nota (0-20) o 'f' para finalizar: ").strip()
                    if nota_input.lower() == 'f':
                        break
                    
                    nota = float(nota_input)
                    
                    if 0 <= nota <= 20:
                        # Se añade la nota a la lista asociada al nombre en el diccionario
                        estudiantes[nombre].append(nota) 
                        print(f"Nota {nota} registrada.")
                    else:
                        print("Nota fuera del rango permitido (0-20).")
                        
                except ValueError:
                    print(" Entrada inválida. Por favor, ingresa un número o 'f'.")

    # --- Opción 3: Mostrar Promedio (Cálculo con Listas) ---
    elif opcion == 3:
        print("\n**Mostrando promedio...**")
        if not estudiantes:
            print(" Aún no hay estudiantes registrados.")
            continue

        nombre = input("Ingresa el nombre del estudiante para calcular el promedio: ").strip().title()

        if nombre not in estudiantes:
            print(f" El estudiante '{nombre}' no se encuentra registrado.")
        else:
            # Obtiene la lista de notas del estudiante
            notas = estudiantes[nombre]
            
            if not notas:
                print(f" El estudiante '{nombre}' no tiene notas registradas.")
            else:
                # El promedio se calcula usando la lista 'notas'
                # Fórmula: sum(notas) / len(notas)
                promedio = sum(notas) / len(notas)
                print(f" El promedio de notas para '{nombre}' es: **{promedio:.2f}**")
                print(f"Notas registradas: {notas}")


    # --- Opción 4: Salir del programa ---
    elif opcion == 4:
        print("\nAdiós! Saliendo del programa...")
        break

    # --- Opción Inválida ---
    else:
        print("\n❌ Opción inválida, intenta de nuevo. Ingresa un número del 1 al 4.")
    