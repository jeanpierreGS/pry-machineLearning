import time

# Definimos las letras de la canción como una lista de líneas
lyrics = [
    "Aunque esto no lo aguanta un papel",
    "Cuando estás, suele brillar si te vas, empieza a llover",
    "Y si pudiera el tiempo retroceder",
    "Regreso cuando te dije",
    "Te voy a besar si me miras así otra ve'",
    "Otra ve'",
    "otra ve'", 
    "otra ve'"
]
bear_ascii = [
    "      .--.              .--.",
    "     : (\\ \". _......_ .\" /) :",
    "      '.    `        `    .'",
    "       /'   _        _   '\\",
    "      /     0}      {0     \\",
    "     |       /      \\       |",
    "     |     /'        '\\     |",
    "      \\   | .  .==.  . |   /",
    "       '._ \\.' \\__/ './ _.'",
    "       /  ``'._-''-_.'``  \\",
    "     /                      \\",
    "    /                        \\"
]
# Función para mostrar las letras
def display_lyrics(lyrics):
    for line in lyrics:
        print(line)  # Imprime la línea actual
        time.sleep(5)  # Espera 4 segundos antes de mostrar la siguiente línea

def display_ascii(ascii_art):
    for line in ascii_art:
        print(line)
        time.sleep(1)
# Llamamos a la función para mostrar las letras
display_lyrics(lyrics)
display_ascii(bear_ascii)
