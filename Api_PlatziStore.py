import requests

# URL base para la API
BASE_URL = 'https://api.escuelajs.co/api/v1/'

# Funciones para interactuar con la API

def get_products():
    print('🔄 Obteniendo productos...')
    try:
        response = requests.get(f'{BASE_URL}products/?offset=0&limit=10')
        response.raise_for_status()  # Lanza una excepción para errores HTTP
        products = response.json()
        print('✅ Productos obtenidos correctamente:')
        if products:
            for product in products:
                print(f"  - ID: {product.get('id', 'N/A')}, Título: {product.get('title', 'N/A')}, Precio: ${product.get('price', 'N/A')}")
        else:
            print("  No hay productos disponibles.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al conectar con la API: {e}")

def post_product():
    print('📝 Creando un nuevo producto...')
    try:
        title = input('  Ingresa el título del producto: ')
        price_str = input('  Ingresa el precio del producto: ')
        description = input('  Ingresa la descripción del producto: ')
        category_id_str = input('  Ingresa el ID de la categoría (ej. 1): ')
        image_url = input('  Ingresa la URL de una imagen: ')

        price = int(price_str)
        category_id = int(category_id_str)
        images_list = [image_url]

        new_product = {
            "title": title,
            "price": price,
            "description": description,
            "categoryId": category_id,
            "images": images_list
        }
        
        response = requests.post(f'{BASE_URL}products/', json=new_product)
        response.raise_for_status()
        created_product = response.json()
        
        print(f'🎉 Producto creado con éxito!')
        print(f"  ID del nuevo producto: {created_product.get('id', 'N/A')}")
        print(f"  Título: {created_product.get('title', 'N/A')}")
    except ValueError:
        print("❌ Entrada no válida. El precio y el ID de categoría deben ser números.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al crear el producto: {e}")
    except Exception as e:
        print(f"❌ Ocurrió un error inesperado: {e}")
        
def put_product():
    print('✏️  Actualizando un producto existente...')
    try:
        product_id_str = input('  Ingresa el ID del producto a actualizar: ')
        product_id = int(product_id_str)
        
        print('📄 Obteniendo datos actuales del producto...')
        response = requests.get(f'{BASE_URL}products/{product_id}')
        
        if response.status_code == 404:
            print(f"❌ No se encontró un producto con ID {product_id}")
            return
        
        response.raise_for_status()
        current_product = response.json()
        print(f"✅ Producto encontrado: {current_product.get('title', 'N/A')}")
        
        updated_title = input(f"  Nuevo título (actual: '{current_product.get('title', 'N/A')}'): ").strip()
        updated_price_str = input(f"  Nuevo precio (actual: ${current_product.get('price', 'N/A')}): ").strip()
        updated_description = input(f"  Nueva descripción (actual: '{current_product.get('description', 'N/A')[:50]}...'): ").strip()
        
        updated_data = {
            "title": updated_title if updated_title else current_product.get('title'),
            "price": int(updated_price_str) if updated_price_str else current_product.get('price'),
            "description": updated_description if updated_description else current_product.get('description'),
            "categoryId": current_product.get('category', {}).get('id') or current_product.get('categoryId'),
            "images": current_product.get('images', [])
        }
        
        if not all([updated_data["title"], updated_data["price"], updated_data["description"], updated_data["categoryId"]]):
            print("❌ Error: Faltan datos requeridos para la actualización")
            print(f"Datos preparados: {updated_data}")
            return
        
        print('🔄 Enviando actualización...')
        response = requests.put(f'{BASE_URL}products/{product_id}', json=updated_data)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 500:
            print("❌ Error 500 del servidor. Posibles causas:")
            print("  - Datos inválidos en la solicitud")
            print("  - Problema temporal del servidor")
            print("  - ID de categoría inválido")
            print(f"  - Datos enviados: {updated_data}")
            try:
                error_response = response.json()
                print(f"  - Respuesta del servidor: {error_response}")
            except:
                print(f"  - Texto de respuesta: {response.text}")
            return
            
        response.raise_for_status()
        updated_product = response.json()
        
        print(f'✔️ Producto con ID {product_id} actualizado con éxito!')
        print(f"  Título: {updated_product.get('title', 'N/A')}")
        print(f"  Precio: ${updated_product.get('price', 'N/A')}")
        print(f"  Descripción: {updated_product.get('description', 'N/A')[:100]}...")
        
    except ValueError as ve:
        print(f"❌ Error de valor: {ve}")
        print("El ID del producto y el precio deben ser números.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error de conexión: {e}")
        if hasattr(e, 'response') and e.response:
            print(f"Status code: {e.response.status_code}")
            print(f"Response: {e.response.text}")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
def delete_product():
    print('🗑️  Eliminando un producto...')
    try:
        product_id_str = input('  Ingresa el ID del producto a eliminar: ')
        product_id = int(product_id_str)

        response = requests.delete(f'{BASE_URL}products/{product_id}')
        response.raise_for_status()
        
        # La API devuelve 'true' si se eliminó correctamente
        result = response.json()
        if result:
            print(f'✅ Producto con ID {product_id} eliminado con éxito!')
        else:
            print(f'⚠️ No se pudo eliminar el producto con ID {product_id}. Es posible que no exista.')

    except ValueError:
        print("❌ El ID del producto debe ser un número.")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al eliminar el producto: {e}")
    except Exception as e:
        print(f"❌ Ocurrió un error inesperado: {e}")

# Bucle principal del menú

def main_menu():
    while True:
        print("\n--- Menú de Gestión de Productos ---")
        print("1. 🛍️  Ver todos los productos")
        print("2. ➕  Crear un nuevo producto")
        print("3. ✏️  Actualizar un producto")
        print("4. 🗑️  Eliminar un producto")
        print("5. 🚪 Salir")
        
        choice = input("👉 Elige una opción (1-5): ")
        
        if choice == '1':
            get_products()
        elif choice == '2':
            post_product()
        elif choice == '3':
            put_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            print("👋 ¡Hasta luego!")
            break
        else:
            print("⚠️ Opción no válida. Por favor, intenta de nuevo.")

# Ejecutamos el menú principal
if __name__ == "__main__":
    main_menu()