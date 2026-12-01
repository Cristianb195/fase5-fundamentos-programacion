# universidad nacional abierta y a distancia 
# curso: fundamentos de programacion 213022
# tutora: Diana Carolina Ortega Orozco
# actividad: fase 5 - evaluacion final poa (problema 3)
# estudiante: Cristian Camilo Bustamante Tique

# funcion para saber cuanto toca pedir de cada producto
def calcular_pedido(actual, minimo):
    # si lo que hay es menor al minimo, se resta para saber cuanto falta
    if actual < minimo:
        faltante = minimo - actual
        return faltante
    else:
        # si alcanza o sobra, no se pide nada
        return 0


# funcion para recorrer la lista y mostrar los resultados
def revisar_inventario(lista_productos):
    print("--- lista de reabastecimiento ---")
    
    # revisamos fila por fila en la matriz
    for producto in lista_productos:
        nombre = producto[1]
        stock_actual = producto[2]
        stock_minimo = producto[3]
        
        # llamamos a la funcion de arriba para hacer el calculo
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        
        print("articulo:", nombre, "- cantidad a pedir:", cantidad_pedir)


# programa principal
# matriz con: [codigo, nombre del articulo, stock actual, stock minimo requerido]
inventario = [
    ["ART-01", "sensor dht11", 4, 15],
    ["ART-02", "arduino uno", 20, 10],
    ["ART-03", "pantalla lcd", 8, 8],
    ["ART-04", "modulo rele", 2, 12],
    ["ART-05", "protoboard", 5, 10]
]

# ejecutamos la funcion principal
revisar_inventario(inventario)

