# Baraja desordenada (13 cartas para ejemplo)
baraja = [
    ['Diamantes', 'K'], ['Corazones', '3'], ['Picas', 'A'], ['Treboles', '10'],
    ['Corazones', 'J'], ['Diamantes', '2'], ['Picas', '9'], ['Treboles', '4'],
    ['Corazones', 'A'], ['Diamantes', 'Q'], ['Treboles', '7'], ['Picas', '5'],
    ['Diamantes', '8']
]

print("Baraja desordenada:")
print(baraja)

# Paso 1: Definir orden manual para palos y valores (sin listas ni index)
def orden_palo(palo):
    if palo == 'Treboles':
        return 1
    elif palo == 'Picas':
        return 2
    elif palo == 'Corazones':
        return 3
    else:  # Diamantes
        return 4

def orden_valor(valor):
    if valor == 'A':
        return 1
    elif valor == '2':
        return 2
    elif valor == '3':
        return 3
    elif valor == '4':
        return 4
    elif valor == '5':
        return 5
    elif valor == '6':
        return 6
    elif valor == '7':
        return 7
    elif valor == '8':
        return 8
    elif valor == '9':
        return 9
    elif valor == '10':
        return 10
    elif valor == 'J':
        return 11
    elif valor == 'Q':
        return 12
    else:  # K
        return 13

# Paso 2: Bubble Sort con prints detallados
def bubble_sort_cartas(lista):
    n = len(lista)
    for i in range(n):
        print(f"\nPasada número {i+1}:")
        for j in range(0, n - i - 1):
            carta_actual = lista[j]
            carta_siguiente = lista[j + 1]

            print(f"  Comparando {carta_actual} con {carta_siguiente}")

            palo_actual = carta_actual[0]
            valor_actual = carta_actual[1]
            palo_siguiente = carta_siguiente[0]
            valor_siguiente = carta_siguiente[1]

            # Comparar por color (negro primero: Treboles y Picas)
            if (palo_actual == 'Corazones' or palo_actual == 'Diamantes') and (palo_siguiente == 'Treboles' or palo_siguiente == 'Picas'):
                print(f"    Intercambiando por color {carta_actual} con {carta_siguiente}")
                lista[j], lista[j+1] = lista[j+1], lista[j]
                continue

            # Si son del mismo color, ordenar por palo
            if ((palo_actual == 'Treboles' or palo_actual == 'Picas') and (palo_siguiente == 'Treboles' or palo_siguiente == 'Picas')) or \
               ((palo_actual == 'Corazones' or palo_actual == 'Diamantes') and (palo_siguiente == 'Corazones' or palo_siguiente == 'Diamantes')):
                if orden_palo(palo_actual) > orden_palo(palo_siguiente):
                    print(f"    Intercambiando por palo {carta_actual} con {carta_siguiente}")
                    lista[j], lista[j+1] = lista[j+1], lista[j]
                    continue

            # Si son del mismo palo, ordenar por número
            if palo_actual == palo_siguiente:
                if orden_valor(valor_actual) > orden_valor(valor_siguiente):
                    print(f"    Intercambiando por valor {carta_actual} con {carta_siguiente}")
                    lista[j], lista[j+1] = lista[j+1], lista[j]

    return lista

print("\nOrdenando la baraja...\n")
baraja_ordenada = bubble_sort_cartas(baraja)

print("\nBaraja ordenada:")
for carta in baraja_ordenada:
    print(carta)