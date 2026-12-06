# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:


define p = Character("")
# El juego comienza aquí.

define c = Character("")

label start:

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" o "bg room.jpg" para que se muestre aquí.

    scene bg room

    # Muestra un personaje: Se usa un marcador de posición. Es posible
    # reemplazarlo añadiendo un archivo llamado "eileen happy.png" al directorio
    # 'images'.



    # Presenta las líneas del diálogo.


    p   "Es tarde por la noche" #Crear un fondo pixel rojo, sobre una muralla y calle
    p   "Las luces zumban. Hay poco gente. Voy con la mirada baja por no cruzar miradas con nadie"
    p   "Una figura se separa de la pared y extiende su mano"  # Mano extendiendose con un papel
    p   "Escucho su voz, pero no me atrevo a mirar"

    c   "----^~@n# !%C\| T_$@) @$#$%O PARA @#$%(*"


    P   "Tiene una sonrisa. Nose si es amable. No se que quiere"
    c   "---- ^^^^@#$% )&^%"

    p   "Tomo el papel porqie es lo unico que puedo hacer."
    p   "El papel esta frio. Lo miro: manchas, lineas, algo que deberia ser texto."
    p   "No lo leo. No puedo. Lo guardo en el bolsillo sin mirarlo mas."

    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"

    p   "No entiendo, que quieres"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    P   "Sigo sin entender dejame en paz"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    P   "dejame..."
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "En..."
    p   "PAZ...."
    
    p   "No logro enter que paso, solo avanze sin mirar atras"
    p   "Sentia su mirada en la espalda en cada momento"
    #Podria crear una esena en donde se le de la opcion de mirar atras muchas veces, pero no lo hace

    p   "El semaforo esta en rojo. No pasa ningun auto, pero espero igual. Siempre espero...."
    
    # Finaliza el juego:

    return
