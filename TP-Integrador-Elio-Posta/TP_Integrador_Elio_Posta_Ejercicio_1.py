
nombre_cliente = input("Ingrese su nombre: ")
while not nombre_cliente.isalpha():
    nombre_cliente = input("Error. Ingrese un nombre válido (solo letras): ")

cantidad_productos = input("Ingrese la cantidad de productos: ")
while not cantidad_productos.isdigit() or int(cantidad_productos) <= 0:
    cantidad_productos = input("Error. Ingrese un número entero mayor a 0: ")
cantidad_productos = int(cantidad_productos)

lista = []
total_con_descuento = 0
total_sin_descuento = 0
ahorro_total = 0
for i in range(cantidad_productos):
	precio = float(input(f"Ingrese el precio del producto {i + 1}: "))
	tiene_descuento = input("¿Tiene descuento? (S/N): ")
	total_sin_descuento += precio
	lista.append((precio, tiene_descuento.upper()))
print(f"Cliente: {nombre_cliente}")
print(f"Cantidad de productos: {cantidad_productos}")
for idx, (precio, tiene_descuento) in enumerate(lista):
	if tiene_descuento == "S":
		precio_con_descuento = precio * 0.9
		total_con_descuento += precio_con_descuento
		print(f"Producto {idx + 1} - Precio: ${precio:.2f}   Descuento aplicado: (S/N): s")
	else:
		total_con_descuento += precio
		print(f"Producto {idx + 1} - Precio: ${precio:.2f}   Descuento aplicado: (S/N): n")
  
ahorro_total = total_sin_descuento - total_con_descuento
promedio_por_producto = total_con_descuento / cantidad_productos
print(f"Total sin descuento: ${total_sin_descuento:.2f}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")
	
 