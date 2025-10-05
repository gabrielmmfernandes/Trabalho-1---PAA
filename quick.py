import random
import time
import matplotlib.pyplot as plt


# Variáveis globais para contagem de comparações e trocas

comparacoes = 0
trocas = 0


# Função para resetar contadores antes de cada execução


def reset_contadores():
    global comparacoes, trocas
    comparacoes = 0
    trocas = 0


# Quicksort Recursivo padrão


def quicksort_recursivo(arr):
    global comparacoes, trocas
    if len(arr) <= 1:  # Base da recursão
        return arr
    comparacoes += 1
    pivot = arr[len(arr)//2]  # Escolhe pivô central
    left, middle, right = [], [], []
    for x in arr:
        comparacoes += 1
        if x < pivot:
            left.append(x)
            trocas += 1
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
            trocas += 1
    # Recursão em sublistas e combinação
    return quicksort_recursivo(left) + middle + quicksort_recursivo(right)


# Insertion Sort para uso em Quicksort Híbrido


def insertion_sort(arr, left, right):
    global comparacoes, trocas
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        comparacoes += 1
        while j >= left and arr[j] > key:
            comparacoes += 1
            arr[j + 1] = arr[j]
            trocas += 1
            j -= 1
        arr[j + 1] = key
        trocas += 1


# Função de partição padrão do Quicksort


def partition(arr, low, high):
    global comparacoes, trocas
    pivot = arr[(low + high)//2]  # Pivô central
    i, j = low, high
    while i <= j:
        comparacoes += 1
        while arr[i] < pivot:
            comparacoes += 1
            i += 1
        while arr[j] > pivot:
            comparacoes += 1
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]  # Troca elementos
            trocas += 1
            i += 1
            j -= 1
    return i, j


# Escolha do pivô usando mediana de três elementos


def mediana_de_tres(arr, low, high):
    a, b, c = arr[low], arr[(low+high)//2], arr[high]
    if a > b:
        a, b = b, a
    if b > c:
        b, c = c, b
    if a > b:
        b = a
    return b


# Partição usando mediana de três


def partition_mediana(arr, low, high):
    global comparacoes, trocas
    pivot = mediana_de_tres(arr, low, high)
    i, j = low, high
    while i <= j:
        comparacoes += 1
        while arr[i] < pivot:
            comparacoes += 1
            i += 1
        while arr[j] > pivot:
            comparacoes += 1
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            trocas += 1
            i += 1
            j -= 1
    return i, j


# Quicksort híbrido com Insertion Sort


def quicksort_hibrido(arr, low, high, M):
    if high - low + 1 <= M:  # Usa Insertion Sort para pequenos subarrays
        insertion_sort(arr, low, high)
    else:
        i, j = partition(arr, low, high)
        if low < j:
            quicksort_hibrido(arr, low, j, M)
        if i < high:
            quicksort_hibrido(arr, i, high, M)


# Quicksort híbrido usando mediana de três


def quicksort_hibrido_mediana(arr, low, high, M):
    if high - low + 1 <= M:
        insertion_sort(arr, low, high)
    else:
        i, j = partition_mediana(arr, low, high)
        if low < j:
            quicksort_hibrido_mediana(arr, low, j, M)
        if i < high:
            quicksort_hibrido_mediana(arr, i, high, M)


# Geração de massas de teste variadas


def gerar_massas(n=1000):
    base = [random.randint(0, 10000) for _ in range(n)]
    return {
        "Aleatório": base.copy(),
        "Ordenado": sorted(base),
        "Inverso": sorted(base, reverse=True),
        "Repetido": [random.randint(0, 10) for _ in range(n)],
        "Pior caso": list(range(n, 0, -1))  # vetor para pior caso
    }


# Mede tempo e contadores de um algoritmo


def medir_algoritmo(func, arr, *args):
    reset_contadores()
    inicio = time.perf_counter()
    resultado = func(arr, *args)
    fim = time.perf_counter()
    return fim - inicio, comparacoes, trocas

# Determina empiricamente valor ótimo de M para o híbrido


def determinar_M_otimo(n=1000, testes=5):
    valores_M = list(range(5, 51, 5))  # Testa M de 5 a 50
    tempos = []
    for M in valores_M:
        soma_tempo = 0
        for _ in range(testes):
            arr = [random.randint(0, 10000) for _ in range(n)]
            t, _, _ = medir_algoritmo(
                quicksort_hibrido, arr.copy(), 0, len(arr)-1, M)
            soma_tempo += t
        tempos.append(soma_tempo / testes)
    melhor_M = valores_M[tempos.index(min(tempos))]
    print(f"Valor ótimo de M determinado empiricamente: {melhor_M}")
    return melhor_M


# Executa todos os testes e gera gráfico comparativo


def executar_testes(n=1000, repeticoes=5):
    M_otimo = determinar_M_otimo(n, repeticoes)  # encontra M ideal
    massas = gerar_massas(n)
    resultados = {"Recursivo": {}, "Híbrido": {}, "Mediana": {}}

    print(f"\nTestes com n={n}, M={M_otimo}, repetições={repeticoes}\n")
    for tipo, dados in massas.items():
        tempos_r, comp_r, troc_r = [], [], []
        tempos_h, comp_h, troc_h = [], [], []
        tempos_m, comp_m, troc_m = [], [], []

        for _ in range(repeticoes):
            arr1 = dados.copy()
            arr2 = dados.copy()
            arr3 = dados.copy()

            t, c, tr = medir_algoritmo(lambda a: quicksort_recursivo(a), arr1)
            tempos_r.append(t)
            comp_r.append(c)
            troc_r.append(tr)

            t, c, tr = medir_algoritmo(
                quicksort_hibrido, arr2, 0, len(arr2)-1, M_otimo)
            tempos_h.append(t)
            comp_h.append(c)
            troc_h.append(tr)

            t, c, tr = medir_algoritmo(
                quicksort_hibrido_mediana, arr3, 0, len(arr3)-1, M_otimo)
            tempos_m.append(t)
            comp_m.append(c)
            troc_m.append(tr)

        resultados["Recursivo"][tipo] = (
            sum(tempos_r)/repeticoes, sum(comp_r)//repeticoes, sum(troc_r)//repeticoes)
        resultados["Híbrido"][tipo] = (
            sum(tempos_h)/repeticoes, sum(comp_h)//repeticoes, sum(troc_h)//repeticoes)
        resultados["Mediana"][tipo] = (
            sum(tempos_m)/repeticoes, sum(comp_m)//repeticoes, sum(troc_m)//repeticoes)

    # Exibe resultados tabulares
    print(f"{'Tipo':<12}{'Algoritmo':<15}{'Tempo(s)':<12}{'Comp':<10}{'Troc':<10}")
    for tipo in massas.keys():
        for algo in resultados.keys():
            t, c, tr = resultados[algo][tipo]
            print(f"{tipo:<12}{algo:<15}{t:<12.6f}{c:<10}{tr:<10}")

    # Gráfico comparativo de tempos
    plt.figure(figsize=(10, 6))
    for algo in resultados.keys():
        plt.plot(list(massas.keys()), [resultados[algo][tipo][0]
                 for tipo in massas.keys()], marker='o', label=algo)
    plt.xlabel("Tipo de vetor")
    plt.ylabel("Tempo médio (s)")
    plt.title(f"Comparação entre algoritmos (n={n}, M={M_otimo})")
    plt.legend()
    plt.grid(True)
    plt.show()


# Main
if __name__ == "__main__":
    executar_testes()
