notas = []
reprobados =[]
aprob = 0
reprob = 0
menu = int(input("|1 ingresar nota | |2 modificar notas | |3 ver notas| |4 salir |"))

while  menu != 4: 
        if menu ==1:
            nombre = input("Ingresa el nombre del estudiante")
            try:
                calificacion = float(input("Ingresa la nota del estudiante"))
                if calificacion >=1.0 and calificacion <=5.0:
                    notas.append([nombre,calificacion])
                    if calificacion >=3.0:
                         aprob +=1
                    elif calificacion <3.0:
                        reprob  +=1
            except:
                print ("nota invalida")       
            menu = int(input("|1 ingresar nota | |2 modificar notas | |3 ver notas| |4 salir |"))
        if menu == 2:
                if len(notas)==0:
                    print("no hay notas guardadas")
                else:
                    print("las notas disponibles para modificar son:")
                    for i,datos in enumerate(notas,start=1): 
                        print(f"{i} {datos[0]} {datos[1]}")
                    try:
                        indice = int("ingresa el numero del estudiante al que quieres modificar la nota")-1
                        if 0<=indice and indice <len(notas):
                            print("creando otra nota")
                            nombre = input("ingresa el nombre del estudiante")
                            calificacion = float(input("Ingresa la nota del estudiante"))
                            if calificacion >=1.0 and calificacion <=5.0:
                                notas.append([nombre,calificacion])
                                if calificacion >=3.0:
                                    aprob =+ 1
                                else:
                                    reprob =+ 1
                            else:
                                #nota no valida y un ciclo while para repetir cuantas veces sea necesario
                                    
#recordar hacer la lista para reprobados
#dentro de pedir la lista de reprobados hacer que con input lanze los correos los reprobados