# Importación de las librerías necesarias
import requests
import json
import os
from PIL import Image
from io import BytesIO

print('Bienvenido a la Pokédex')

# Solicitar el nombre del Pokémon al usuario
pokemon = input('Introduce el nombre de un Pokémon: ').strip().lower()

# Construir la URL de la API
url = f'https://pokeapi.co/api/v2/pokemon/{pokemon}'

try:
    # Realizar la petición a la API
    respuesta = requests.get(url)

    # Validar los códigos de estado
    if respuesta.status_code == 404:
        print('Error, el Pokémon no existe')

    elif respuesta.status_code != 200:
        print('Ha ocurrido un error al consultar la API')

    else:
        # Convertir la respuesta a un diccionario
        datos = respuesta.json()

        # Obtener los datos principales del Pokémon
        nombre = datos['name']
        peso = datos['weight'] / 10
        altura = datos['height'] / 10
        imagen = datos['sprites']['front_default']

        # Crear listas para almacenar la información
        movimientos = []
        habilidades = []
        tipos = []

        # Obtener los movimientos del Pokémon
        for movimiento in datos['moves']:
            movimientos.append(movimiento['move']['name'])

        # Obtener las habilidades del Pokémon
        for habilidad in datos['abilities']:
            habilidades.append(habilidad['ability']['name'])

        # Obtener los tipos del Pokémon
        for tipo in datos['types']:
            tipos.append(tipo['type']['name'])

        # Mostrar la información en la terminal
        print(f'\nNombre: {nombre}')
        print(f'Peso: {peso} kg')
        print(f'Altura: {altura} m')
        print(f'Tipos: {", ".join(tipos)}')
        print(f'Habilidades: {", ".join(habilidades)}')
        print(f'Movimientos: {", ".join(movimientos)}')

        # Organizar la información en un diccionario
        informacionPokemon = {
            'nombre': nombre,
            'peso': peso,
            'altura': altura,
            'tipos': tipos,
            'habilidades': habilidades,
            'movimientos': movimientos,
            'imagen': imagen
        }

        # Crear la carpeta pokedex si no existe
        os.makedirs('pokedex', exist_ok=True)

        # Crear el archivo JSON y guardar la información
        with open(f'pokedex/{nombre}.json', 'w', encoding='utf-8') as archivo:
            json.dump(informacionPokemon, archivo, indent=4)

        print('\nInformación guardada correctamente')

        # Comprobar si el Pokémon tiene una imagen
        if imagen:
            respuestaImagen = requests.get(imagen)

            # Obtener y mostrar la imagen con Pillow
            if respuestaImagen.status_code == 200:
                imagenPokemon = Image.open(BytesIO(respuestaImagen.content))
                imagenPokemon.show()
            else:
                print('No se pudo cargar la imagen')
        else:
            print('El Pokémon no tiene imagen disponible')

# Manejar posibles errores de conexión
except requests.exceptions.RequestException:
    print('Error de conexión')