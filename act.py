def sumaLista(valor, lst):
    ult = len(lst)-1
    return sumaL(valor, lst, ult, 0)
    

def sumaL(valor, lst, pos, suma):
    if pos == 0:
        if lst[pos] >= valor:
            return suma + lst[pos]
        else:
            return suma
    else:
        s = suma
        if lst[pos] >= valor:
            s = suma + lst[pos]
        return sumaL(valor, lst, pos - 1, s)

lista = [9,12,10,7,15,20]

print(sumaLista(10, lista))