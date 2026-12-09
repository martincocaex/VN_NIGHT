define p = Character("")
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
    play music "audio/bgm/estatica.mp3" fadein 3.0 loop volume 0.3
    scene bg_calle_ 
    with fade

    p   "Es tarde por la noche" #Crear un fondo pixel rojo, sobre una muralla y calle
    p   "Las luces zumban. Hay poca gente. Voy con la mirada baja para no cruzar miradas con nadie"
    p   "Una figura se separa de la pared y extiende su mano"  # Mano extendiéndose con un papel
    p   "Escucho su voz, pero no me atrevo a mirar"

    c "----^~@n# !&C\\| T_$@) @$#$&O PARA @#$&(*"


    p   "Tiene una sonrisa. No sé si es amable. No sé qué quiere"
    c   "---- ^^^^@#$ )& v^"

    
    # sonido de papel
    
    scene bg_papel_ 
    with dissolve
       
    p   "Veo un papel en mi vista"
    p   "Tomo el papel porque es lo único que puedo hacer."
    p   "El papel está frío. Lo miro: manchas, líneas, algo que debería ser texto."
    p   "No lo leo. No puedo. Lo guardo en el bolsillo sin mirarlo más."

    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"

    p   "No entiendo, ¿qué quieres?"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "Sigo sin entender, déjame en paz"
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "déjame..."
    c   "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "En..."
    c  "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
    p   "PAZ...."
    

    # Corte con cambio de música y escena, podría poner un sonido de una mujer llorando y cambiar la escena de golpe
    
    scene bg_calle_ with fade

    p   "No logro entender qué pasó, solo avancé sin mirar atrás"
    p   "Sentía su mirada en la espalda en cada momento"
    # Podría crear una escena en donde se le dé la opción de mirar atrás y mostrar algo oscuro sin música

    label escena_pasillo:

    "Caminas por el pasillo en silencio."
    "Sientes que algo te sigue."

    menu:
        "Mirar hacia atrás":
            jump mirar_atras

        "Seguir adelante":
            jump historia_principal


    label mirar_atras:

        $ veces_atras = 0

        "Miras hacia atrás... no hay nada."

        while veces_atras < 3:
            menu:
                "La sensación no se va."

                "Mirar hacia atrás otra vez":
                    $ veces_atras += 1
                    "Sigues sin ver nada."

                "Seguir adelante":
                    jump historia_principal

        # Llegó a las 3 veces extra
        play sound "audio/sfx/mujer_llorando.mp3"

        window hide
        $ renpy.pause(0.1, hard=True)

        while renpy.music.get_playing(channel="sound"):
            $ renpy.pause(0.1, hard=True)

        window show
        "..."
        "Es el sonido de una mujer llorando."
        "Muy cerca de ti..."

    jump historia_principal

    
    label historia_principal:

        "Sigues caminando, con el corazón acelerado."
        # aquí continúa tu historia
        


    scene bg_semaforo_ with dissolve
    p   "El semáforo está en rojo. No pasa ningún auto, pero espero igual. Siempre espero...."
    p   "Un hombre alto, tan alto que no logro ver su cara."
    p   "Si alzo mi mirada para arriba puede ser que lo mire"
    p   "Pero no quiero, tengo miedo..., no quiero chocar la mirada con alguien, el solo hecho de pensar en mirar a alguien a los ojos me aterra tanto como si me estuvieran matando"

  
    
    h   "—Q@* fr#o $a/e,"
    p   "Quiero responder. De verdad quiero. Quiero lograr ser alguien normal por una vez. Pero no sé qué me dijo, así que no sé qué contestar. Y mientras pienso en qué decir, ya pasaron demasiados segundos"

    h   "—0_3\|?"

    p   "Las palabras me congelan el cuerpo, no sé qué hacer."
    p   "El semáforo se pone en verde. No me muevo."
    p   "¿Siempre fue así? Antes también me costaba, pero lograba atrapar una palabra, dos. Ahora las voces de los demás son sonidos sueltos que flotan."
    p   "¿Cuándo dejé de entender a las personas? ¿O siempre hablaron así y recién ahora me doy cuenta?"
    p   "El semáforo vuelve a rojo."
    p   "Cruzo igual...."

    #fin del semáforo

    scene bg_callejon_obscuro_ with fade

    p   "Corto camino por un callejón. Está más oscuro de lo que recordaba."
    p   "Se escuchan golpes. Un forcejeo. Algo que cae"
    p   "—¡Ayúdame! ¡Por f*vor, ay|da!"
    p   "Es una chica. Está en el suelo, contra la pared, y hay sombras a su alrededor. Voces bajas y rápidas. Ella grita; lo sé porque su cara está torcida y su boca está muy abierta. Pero lo único que llega hasta mí es un ruido espeso, sin significado."
    p   "—¡Por f#vor! ¡Me est*n r)bando! ¡Llam_ a al|uien!"
    p   "Quiero entender qué pasa. Quiero entender qué necesita."
    p   "Doy un paso, y las voces se enredan más y más"
    m   "k# @!~ q&* z^+ p|? w<> x=; v_- j,. b/: n` t( y) g@ h$ m& r* d^ s~ c| f? l< u> e= a; o_ i-"
    p   "No doy un paso más.."
    p   "El ruido es tan fuerte que me duelen los oídos"
    p   "Me toco el oído izquierdo.."
    p   "Noto sangre, mejor me alejo antes de que sangre más"
    p   "Estoy al otro lado del callejón. No sé cuánto tiempo llevo parado aquí. Detrás de mí las voces siguen, cada vez más débiles, hasta que se apagan."
    p   "¿Qué estaba pasando? ¿Qué me estaba diciendo? Si hubiera entendido, ¿habría hecho algo distinto?"
    p   "No, no cambiaría nada, nunca cambia nada..."
    p   "El silencio llega por fin..."

    # entrada a la casa

    scene bg_pc with dissolve
    

    p   "Llego a casa. No recuerdo cómo." # bg cuarto oscuro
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

    stop music fadeout 4.0
    # Finaliza el juego:

    return