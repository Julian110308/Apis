#Funcion para obtener el clima de una ciudad usando la API de OpenWeatherMap
def obtener_clima(API_KEY, ciudad):
    # Importar la librería requests para realizar solicitudes HTTP
    import requests
    
    # Verificar que la API Key y la ciudad no estén vacías
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
    
    # Realizar la solicitud GET a la API y manejar posibles errores
    try:
        response = requests.get(url)
        datos = response.json()
        
        temperatura = datos['main']['temp']
        humedad = datos['main']['humidity']
        descripcion = datos['weather'][0]['description']
        pais = datos['sys']['country']
        zona_horaria = datos['timezone']
        velocidad_viento = datos['wind']['speed']
        latitud = datos['coord']['lat']
        longitud = datos['coord']['lon']
        
        return {
            "ciudad": ciudad,
            "temperatura": temperatura,
            "humedad": humedad,
            "descripcion": descripcion,
            "pais": pais,
            "zona_horaria": zona_horaria,
            "velocidad_viento": velocidad_viento,
            "latitud": latitud,
            "longitud": longitud
        }
    
    # Manejar errores de conexión o respuesta    
    except requests.RequestException as e:
        print(f"❌ Error al obtener los datos del clima: {e}")
        return None
    
API_KEY = input("Ingresa tu API Key aquí: ") # Solicitar la API Key al usuario
ciudad = input("Ingrese el nombre de la ciudad: ") # Solicitar el nombre de la ciudad al usuario
clima = obtener_clima(API_KEY, ciudad) # Obtener el clima de la ciudad

# Imprimir la información del clima si se obtuvo correctamente
if clima:
    print(f"🌍 Clima en {clima['ciudad']}:")
    print(f"🌡️ Temperatura: {clima['temperatura']}°C")
    print(f"💧 Humedad: {clima['humedad']}%")
    print(f"📋 Descripción: {clima['descripcion']}")
    print(f"🌎 País: {clima['pais']}")
    print(f"⏰ Zona horaria: {clima['zona_horaria']} segundos desde UTC")
    print(f"💨 Velocidad del viento: {clima['velocidad_viento']} m/s")
    print(f"🌐 Latitud: {clima['latitud']}, Longitud: {clima['longitud']}")
    print(f"🌐 Lngitud: {clima['longitud']}")
# Verificar si se obtuvo la información del clima
else:
    print("❌ No se pudo obtener la información del clima.")