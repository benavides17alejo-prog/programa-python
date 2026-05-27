# =============================================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código: 213022)
# 
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 2 (Gestión de precios de menú)
# Estudiante: Dylan Alejandro Reyes Benavides
# =============================================================================

def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Función (módulo) que calcula el precio final de un producto aplicando
    la lógica de negocio: 15% de descuento si pertenece a la categoría objetivo
    y su precio base es estrictamente mayor al umbral definido.
    """
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Lógica de Negocio: Verificar condiciones para aplicar el 15% de descuento
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio base si no se cumplen las condiciones
        precio_final = precio_base
        
    return precio_final


def generar_informe_menu():
    """
    Función principal encargada de inicializar la matriz de datos,
    solicitar los parámetros de la promoción y generar el reporte final.
    """
    print("====================================================")
    # Datos Iniciales: Matriz con 6 productos de diversas categorías
    # Estructura: [Nombre del Producto, Categoría, Precio Base]
    menu_restaurante = [
        ["Hamburguesa Angus", "Comida Rapida", 25000],
        ["Pizza Pepperoni", "Comida Rapida", 18000],
        ["Lasagna de Carne", "Pasta", 22000],
        ["Espagueti Carbonara", "Pasta", 15000],
        ["Filete de Mignon", "Carnes", 45000],
        ["Pechuga a la Plancha", "Carnes", 20000]
    ]
    
    # Parámetros de la promoción definidos para la ejecución
    categoria_promocion = "Comida Rapida"
    umbral_minimo = 16000
    
    print("            INFORME DE PROMOCIONES DE MENÚ          ")
    print("====================================================")
    print(f"Categoría objetivo: {categoria_promocion}")
    print(f"Umbral de precio base: ${umbral_minimo:,}")
    print("Condición: 15% desc. si coincide categoría y precio > umbral.")
    print("----------------------------------------------------\n")
    
    # Encabezados del reporte formativo
    print(f"{'Producto':<22} | {'Categoría':<15} | {'Precio Base':<12} | {'Precio Final':<12}")
    print("-" * 70)
    
    # Recorrido de la matriz y procesamiento de cada producto
    for producto in menu_restaurante:
        nombre_prod = producto[0]
        cat_prod = producto[1]
        precio_b = producto[2]
        
        # Llamado al módulo para calcular el precio final
        precio_f = calcular_precio_final(producto, categoria_promocion, umbral_minimo)
        
        # Salida formateada con alineación y separadores de miles
        print(f"{nombre_prod:<22} | {cat_prod:<15} | ${precio_b:<11,} | ${precio_f:<11,.2f}")
        
    print("====================================================")


# Punto de entrada del programa
if __name__ == "__main__":
    generar_informe_menu()
    
