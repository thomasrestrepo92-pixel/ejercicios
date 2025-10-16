tareas = []
while True:
    tarea=input("ingrese una tarea (digita 'salir' para terminar)")
    if tarea.lower() == "salir":
        break
    tareas.append(tarea)
    print("tareas resgistradas :", tareas)