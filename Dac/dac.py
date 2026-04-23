import random 

def max_cruce(A, izq, mid, der):

    suma_izq = float('-inf')
    suma_actual = 0
    for i in range(mid, izq - 1, -1):
        suma_actual += A[i]
        if suma_actual > suma_izq:
            suma_izq = suma_actual
             
    suma_der = float('-inf')
    suma_actual = 0
    for i in range(mid + 1, der + 1):
        suma_actual += A[i]
        if suma_actual > suma_der:
            suma_der = suma_actual
            
    return suma_izq + suma_der

def max_subarreglo_recursivo(A, izq, der):
   
    if izq == der:
        return A[izq]
        
    mid = (izq + der) // 2
    
    max_izq = max_subarreglo_recursivo(A, izq, mid)
    max_der = max_subarreglo_recursivo(A, mid + 1, der)
    
    max_cruza = max_cruce(A, izq, mid, der)
    
    return max(max_izq, max_der, max_cruza)

def suma_maxima_subarreglo(A):
    
    if not A:
        return 0
    return max_subarreglo_recursivo(A, 0, len(A) - 1)

casos_prueba = [
    [-2, 1, -3, 4, -1, 2, 1, -5, 4], # [Caso1] Esperado: 6
    [-1, -2, -3, -4],                # [Caso2] Esperado: -1
    [5, 4, -1, 7, 8],                # [Caso3] Esperado: 23
    [1],                             # [Caso4] Esperado: 1
    [2, -1, 2, 3, 4, -1]             # [Caso5] Esperado: 10
]

for i, caso in enumerate(casos_prueba, 1):
    resultado = suma_maxima_subarreglo(caso)
    print(f"[Caso{i}] A={caso} \n  -> Resultado: {resultado}")


    #casos de prueba de mas elementos

tamanos_adicionales = [10, 100, 1000, 10000]

for n in tamanos_adicionales:
  
    caso_aleatorio = [random.randint(-100, 100) for _ in range(n)]
    casos_prueba.append(caso_aleatorio)

for i, caso in enumerate(casos_prueba, 1):
    resultado = suma_maxima_subarreglo(caso)
    
    if len(caso) > 15:
       
        vista_arreglo = f"[{', '.join(map(str, caso[:5]))}, ..., {', '.join(map(str, caso[-5:]))}] (longitud: {len(caso)})"
    else:
        vista_arreglo = str(caso)
        
    print(f"[Caso {i}] A={vista_arreglo}")
    print(f"  -> Resultado: {resultado}\n")