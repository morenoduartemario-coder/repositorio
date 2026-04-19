compra = 1200
es_cliente_frecuente = True

if compra > 1000 and es_cliente_frecuente:
    print("Aplica 20% de descuento.")
elif compra > 1000 or es_cliente_frecuente:
    print("Aplica 10% de descuento.")
else:
    print("No aplica descuento.")
