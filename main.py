lista = []
for i in range(3):
    lista.append(input(f"digite o nome da peça {i + 1}: \n"))

for i in range(2, -1, -1):
    lista.pop(i)

# ==============================================================================


stop = "no"
docs = []
while True:
    stop = input("digite o nome do documento, ou digite 'parar' para finalizar: ")
    if stop == "parar":
        break
    docs.append(stop)

for i in range((len(docs) - 1), -1, -1):
    docs.pop(i)

# ==============================================================================


pedidos = []

while True:
    nome = input("digite o nome do pedido: ")
    tempo = input(f"digite o tempo de preparo do(a) {nome}: ")
    pedidos.append((int(tempo), nome))

    stop = input("digite 1 para adicionar mais pedidos ou 0 para parar")
    if int(stop) == 0:
        break

pedidos.sort()
print(pedidos)




