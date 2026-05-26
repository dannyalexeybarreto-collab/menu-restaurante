# 1. Matriz de datos
menu = [
    ["Hamburguesa Gourmet", "Comida", 25000],
    ["Papas Fritas", "Acompañamiento", 8000],
    ["Pizza Personal", "Comida", 18000],
    ["Jugo Natural", "Bebida", 7000],
    ["Malteada de Oreo", "Bebida", 12000],
    ["Volcán de Chocolate", "Postre", 15000]
]

# 2. Función / Módulo de cálculo
def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    categoria = producto[1]
    precio_base = producto[2]
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base * 0.85  # Aplica el 15% de descuento
    return precio_base  # Retorna el precio original si no cumple

# 3. Lógica principal y Salida
CATEGORIA_PROMO = "Comida"
UMBRAL_PROMO = 15000

print("=== REPORTE DE PRECIOS DEL MENÚ ===")
print(f"Promoción: 15% desc. en {CATEGORIA_PROMO} de más de ${UMBRAL_PROMO}\n")

for producto in menu:
    nombre = producto[0]
    precio_base = producto[2]
    
    precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL_PROMO)
    
    print(f"Producto: {nombre}")
    print(f"  > Precio Base:  ${precio_base}")
    print(f"  > Precio Final: ${int(precio_final)}")
    print("-" * 30)
