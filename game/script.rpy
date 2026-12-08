# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:


define p = Character("")
# El juego comienza aquí.

define c = Character("")

define h = Character("")

define m = Character("")




label start:

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" o "bg room.jpg" para que se muestre aquí.



    # Muestra un personaje: Se usa un marcador de posición. Es posible
    # reemplazarlo añadiendo un archivo llamado "eileen happy.png" al directorio
    # 'images'.



    # Presenta las líneas del diálogo.

    scene bg_calle_ 
    with fade

    p   "Es tarde por la noche" #Crear un fondo pixel rojo, sobre una muralla y calle
    p   "Las luces zumban. Hay poco gente. Voy con la mirada baja para no cruzar miradas con nadie"
    p   "Una figura se separa de la pared y extiende su mano"  # Mano extendiendose con un papel
    p   "Escucho su voz, pero no me atrevo a mirar"

    c "----^~@n# !&C\\| T_$@) @$#$&O PARA @#$&(*"


    p   "Tiene una sonrisa. Nose si es amable. No se que quiere"
    c   "---- ^^^^@#$ )& v^"

    # sonido de papel y fondo del papel
    scene bg_papel_ 
    with dissolve
       
    p   "Veo un papel en mi vista"
    p   "Tomo el papel porque es lo unico que puedo hacer."
    p   "El papel esta frio. Lo miro: manchas, lineas, algo que deberia ser texto."
    p   "No lo leo. No puedo. Lo guardo en el bolsillo sin mirarlo mas."

    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"

    p   "No entiendo, que quieres"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "Sigo sin entender dejame en paz"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "dejame..."
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "En..."
    c  "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "PAZ...."
    

    #Corte con cambio de musica y esena podria poner un sonido de una mujer llorando y cambiar la esena de golpe

    p   "No logro enter que paso, solo avanze sin mirar atras"
    p   "Sentia su mirada en la espalda en cada momento"
    #Podria crear una esena en donde se le de la opcion de mirar atras y mostar algo osucro sin musica
    scene bg_calle_ 

    p   "El semaforo esta en rojo. No pasa ningun auto, pero espero igual. Siempre espero...."
    p   "Un hombre alto, tan alto que no logro ver su cara."
    p   "Si alzo mi mirada para arriba puede ser que lo mire"
    p   "Pero no quiero, tengo miedo..., no quiero chocar la mirada con alguien, el solo echo de pensar en mirar a alguien a los ojos me aterra tanto como si me estuvieran matando"

  
    
    h   "—Q@* fr#o $a/e,"
    p   "Quiero responder. De verdad quiero. Quiero lograr ser alguien normal por una vez. Pero nose que me dijo, a si que nose que contestar. Y mientras pienso en que decir, ya pasaron demasiados segundos"

    h   "—0_3\|?"

    p   "Las palabras me congelan el cuerpo, nose que hacer."
    p   "El semáforo se pone en verde. No me muevo."
    p   "Siempre fue así? Antes también me costaba, pero lograba atrapar una palabra, dos. Ahora las voces de los demás son sonidos sueltos que flotan."
    p   "Cuándo dejé de entender a las personas? O siempre hablaron así y recién ahora me doy cuenta?"
    p   "El semáforo vuelve a rojo."
    p   "Cruzo igual...."

    #fin del semaforo


    p   "Corto camino por un callejon. Esta mas oscuro de lo que recordaba."
    p   "Se escuchan golpes. Un forcejeo. Algo que cae"
    p   "—¡Aúdame! ¡Por f*vor, ay|da!"
    p   "Es una chica. Está en el suelo, contra la pared, y hay sombras a su alrededor. Voces bajas y rápidas. Ella grita; lo sé porque su cara está torcida y su boca está muy abierta. Pero lo único que llega hasta mí es un ruido espeso, sin significado."
    p   "—¡Por f#vor! ¡Me est*n r)bando! ¡Llam_ a al|uien!"
    p   "Quiero entender qué pasa. Quiero entender qué necesita."
    p   "Doy un paso, y las voces se enredan mas y mas"
    m   "k# @!~ q&* z^+ p|? w<> x=; v_- j,. b/: n` t( y) g@ h$ m& r* d^ s~ c| f? l< u> e= a; o_ i-"
    p   "No doy un paso mas.."
    p   "El ruido es tan fuerte que me duelen los oidos"
    p   "Me toco el oido izquierdo.."
    p   "Noto sangre, mejor me alejo antes de que sangre mas"
    p   "Estoy al otro lado del callejón. No sé cuánto tiempo llevo parado aquí. Detrás de mí las voces siguen, cada vez más débiles, hasta que se apagan."
    p   "Qué estaba pasando? Qué me estaba diciendo? Si hubiera entendido, habría hecho algo distinto?"
    p   "No, no cambiaria nada, nunca cambia nada..."
    p   "El silencio llega por fin..."

    # entrada a la casa

    p   "Llego a casa. No recuerdo cómo." # bg curto oscuro
    p   "No enciendo la luz. Me siento frente al computador y la pantalla me ilumina la cara."  #pantalla de computador
    p   "Aquí nadie habla. Aquí todo es texto. Puedo leer, releer, editar, borrar. Aquí tengo tiempo."
    p   "Abro un chat. Quiero escribirle a alguien."
    p   "Escribo: Hoy pasó algo."
    p   "Lo borro."
    p   "Escribo: Hoy vi algo y no hice nada."
    p   "Lo borro."
    p   "Escribo una frase. Está bien. Está casi bien. Pero hay otra forma de decirla, y otra, y otra."
    p   "Lo borro."
    p   "Escribo. Borro. Escribo. Borro."
    p   "Muevo el mouse hacia el botón de apagar. La pantalla sigue encendida. Quizás solo un intento más."
    p   "El cursor parpadea."
    p   "Parpadea..."
    p   "Parpadea.."
    p   "Parpadea."

    
    # Finaliza el juego:

    return

