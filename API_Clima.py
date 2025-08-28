import requests

#API Key de OpenWeatherMap
API_KEY = input("Igresa tu API Key aquí:")

#Ciudad para la consulta del clima
ciudad = input("Ingrese el nombre de la ciudad: ")

#URL de la API con la ciudad y la API Key
url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

#Realizar la solicitud GET a la API
response = requests.get(url)

#Verifica si la respuesta fue exitosa (código de estado 200)
if response.status_code == 200:
    datos = response.json() #Convertir la respuesta a formato JSON
    
    #Extraer datos relevantes 
    temperatura = datos['main']['temp']
    humedad = datos['main']['humidity']
    descripcion = datos['weather'][0]['description']
    pais = datos['sys']['country']
    zona_horaria = datos['timezone']
    velocidad_viento = datos['wind']['speed']
    
    #Imprimir la información del clima
    print(f"🌍 Clima en {ciudad}:")
    print(f"🌡️ Temperatura: {temperatura}°C")
    print(f"💧 Humedad: {humedad}%")
    print(f"📋 Descripción: {descripcion}")
    print(f"🌎 País: {pais}")
    print(f"⏰ Zona horaria: {zona_horaria} segundos desde UTC")
    print(f"💨 Velocidad del viento: {velocidad_viento} m/s")
    

else:
    print("❌ Error al obtener los datos del clima. Código de estado:", response.status_code)