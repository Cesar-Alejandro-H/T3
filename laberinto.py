
laberinto_original = [
    ['F',  1,  1,  0,  1,  1,  1,  1,  1],
    [ -2,  0,  0, -1,  0,  1,  0,  1,  0],
    [  1,  1,  0,  1,  1,  1,  0,  1,  0],
    [  0,  1,  0, -1,  0,  0,  0, -1,  0],
    [  1,  1,  1,  1,  1,  1,  1,  1,  0],
    [ -1,  0,  0,  0,  0,  0,  0,  1,  1],  
    [  1,  1,  1,  1, -1,  1,  1,  1,  0],  
    [  1,  0,  0,  1,  0,  1,  0,  1,  0],
    ['I',  1, -1,  1,  1,  1,  0,  1,  1],  
]

FILAS = 9
COLS  = 9

def valor_celda(celda):
    if celda == 'I' or celda == 'F':
        return 1
    return celda

def es_transitable(celda):
    return celda != 0

def imprimir_laberinto(matriz, titulo=""):
    if titulo:
        print(f"\n{'='*45}")
        print(f"  {titulo}")
        print(f"{'='*45}")
    for i, fila in enumerate(matriz):
        fila_str = ""
        for celda in fila:
            if celda == 'F':
                fila_str += f"{'F':>4}"
            elif celda == 'I':
                fila_str += f"{'I':>4}"
            else:
                fila_str += f"{celda:>4}"
        print(f"Fila {i}: {fila_str}")
    print()

def imprimir_solucion(camino):
    print(f"\n{'='*45}")
    print("  MATRIZ CON EL CAMINO SOLUCIÓN")
    print(f"{'='*45}")
    matriz_sol = []
    for fila in laberinto_original:
        matriz_sol.append(list(fila))
    
    for (fi, ci) in camino:
        if matriz_sol[fi][ci] not in ('I', 'F'):
            matriz_sol[fi][ci] = '*'
    
    for i, fila in enumerate(matriz_sol):
        fila_str = ""
        for celda in fila:
            fila_str += f"{str(celda):>4}"
        print(f"Fila {i}: {fila_str}")
    print()

movimientos = [(1, 0), (0, 1), (-1, 0), (0, -1)]
nombres_mov = ["abajo", "derecha", "arriba", "izquierda"]

solucion_encontrada = [False]
camino_final = []

def backtracking(fila, col, vidas, visitado, camino, paso):
    global solucion_encontrada, camino_final

    if solucion_encontrada[0]:
        return

    # Llegamos al final
    if fila == 0 and col == 0:
        solucion_encontrada[0] = True
        camino_final = list(camino)
        print(f"\n*** RATON LLEGO A LA SALIDA en el paso {paso} con {vidas} vida(s) ***\n")
        return

    for idx, (df, dc) in enumerate(movimientos):
        nf = fila + df
        nc = col  + dc

        if 0 <= nf < FILAS and 0 <= nc < COLS:
            celda = laberinto_original[nf][nc]

            if celda == 0 or visitado[nf][nc]:
                continue

            costo = valor_celda(celda)
            nuevas_vidas = vidas

            if costo == -1:
                nuevas_vidas = vidas - 1
            elif costo == -2:
                nuevas_vidas = vidas - 2

            if nuevas_vidas <= 0:
                print(f"  Paso {paso+1}: Intentar {nombres_mov[idx]} -> [{nf}][{nc}] INVIABLE (vidas: {vidas} - {abs(costo)} = {nuevas_vidas})")
                continue

            print(f"  Paso {paso+1}: Mover {nombres_mov[idx]} -> [{nf}][{nc}] | celda={celda} | vidas={nuevas_vidas}")

            visitado[nf][nc] = True
            camino.append((nf, nc))

            backtracking(nf, nc, nuevas_vidas, visitado, camino, paso + 1)

            if solucion_encontrada[0]:
                return

            # retroceder
            print(f"  [Backtrack] Retrocediendo desde [{nf}][{nc}], volver a [{fila}][{col}]")
            visitado[nf][nc] = False
            camino.pop()


imprimir_laberinto(laberinto_original, "LABERINTO ORIGINAL")

visitado = [[False]*COLS for _ in range(FILAS)]
camino   = [(8, 0)]
visitado[8][0] = True
vidas_iniciales = 3

print("Inicio del recorrido desde [8][0] con 3 vidas\n")
print(f"{'='*45}")
print("  RECORRIDO PASO A PASO")
print(f"{'='*45}")

backtracking(8, 0, vidas_iniciales, visitado, camino, 0)

if solucion_encontrada[0]:
    print("RESULTADO: El raton LOGRO salir del laberinto.")
    print(f"Camino recorrido ({len(camino_final)} celdas):")
    for pos in camino_final:
        print(f"  -> {pos}")
    imprimir_solucion(camino_final)
else:
    print("RESULTADO: El raton NO pudo salir del laberinto.")
