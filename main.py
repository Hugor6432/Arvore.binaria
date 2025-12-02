from binarytree import Node, build

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

def criar_bst_balanceada(valores):
    if not valores:
        return None
    meio = len(valores) // 2
    raiz = No(valores[meio])
    raiz.esq = criar_bst_balanceada(valores[:meio])
    raiz.dir = criar_bst_balanceada(valores[meio+1:])
    return raiz

def imprimir_in_iterativo(raiz):
    pilha = []
    atual = raiz
    while True:
        if atual is not None:
            pilha.append(atual)
            atual = atual.esq
        elif pilha:
            atual = pilha.pop()
            print(atual.valor, end=" ")
            atual = atual.dir
        else:
            break
    print()

def ler_arquivo(nome):
    valores = []
    with open(nome, "r") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha == "":
                continue
            try:
                valores.append(int(linha))
            except ValueError:
                pass
    return valores

def print_arvore(raiz):
    if not raiz:
        print("Árvore vazia!")
        return
    def converter(no):
        if no is None:
            return None
        return Node(no.valor, converter(no.esq), converter(no.dir))
    arv_bin = converter(raiz)
    print(arv_bin)

def menu_operacoes(valores):
    valores = valores.copy()
    while True:
        print("\n======= MENU =======")
        print("1 - Inserir número")
        print("2 - Remover número")
        print("3 - Buscar número")
        print("4 - Sair")
        opc = input("Escolha uma opção: ")

        if opc == "4":
            print("Saindo do programa...")
            break

        try:
            num = int(input("Informe o número: "))
        except:
            print("Número inválido!")
            continue

        if opc == "1":
            if num not in valores:
                valores.append(num)
                valores.sort()
                print("Número inserido!")
            else:
                print("Número já existe na árvore!")

        elif opc == "2":
            if num in valores:
                valores.remove(num)
                print("Número removido!")
            else:
                print("Número não existe!")

        elif opc == "3":
            if num in valores:
                print("Número encontrado!")
            else:
                print("Número NÃO encontrado.")
        else:
            print("Opção inválida!")
            continue

        raiz = criar_bst_balanceada(valores)
        print("\nÁrvore atualizada:")
        print_arvore(raiz)
        print("\nEm ordem:")
        imprimir_in_iterativo(raiz)

    return valores

arquivo = "number.txt"
valores = ler_arquivo(arquivo)

if not valores:
    print("Nenhum número válido encontrado no arquivo!")
    exit()

valores.sort()
raiz = criar_bst_balanceada(valores)

print("Árvore Inicial:")
print_arvore(raiz)
print("\nEm ordem:")
imprimir_in_iterativo(raiz)

menu_operacoes(valores)
