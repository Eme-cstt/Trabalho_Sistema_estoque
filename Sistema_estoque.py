from datetime import datetime  # biblioteca usada para registrar a data e hora das movimentacoes

print("Bem-vindo ao sistema de controle de estoque")


estoque = {}       # dicionario que guarda os produtos cadastrados (chave = id do produto)
movimentacao = []  # lista que guarda o historico de todas as entradas e saidas


# Cadastra um novo produto no estoque, caso o id ainda nao exista
def cadastrar_produtos(id, nome, quantidade):
    if id in estoque:
        print("erro: produto já cadastrado")  # impede cadastrar o mesmo produto duas vezes
    else:
        produto = {"nome": nome, "quantidade": quantidade}
        estoque[id] = produto  # adiciona o novo produto ao dicionario de estoque


cadastrar_produtos("1", "canetas", 10)  # cadastro de teste


# Registra a entrada (aumento) de quantidade de um produto ja cadastrado
def registrar_entrada(id, quantidade, responsavel):
    if not id in estoque:
        print("produto não encontrado, cadastre-o primeiro")  # produto precisa existir antes da entrada
    else:
        estoque[id]["quantidade"] += quantidade  # soma a quantidade recebida ao saldo atual
        print(f"o novo saldo em {estoque[id]['quantidade']}")

        # monta o registro da movimentacao com data e responsavel
        nova_movimentacao = {
            "tipo": "entrada",
            "produto": id,
            "quantidade": quantidade,
            "responsavel": responsavel,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        }
        movimentacao.append(nova_movimentacao)  # adiciona a movimentacao no historico


# Registra a saida (retirada) de quantidade de um produto, validando o saldo disponivel
def registrar_saida(id, quantidade, responsavel):
    if not id in estoque:
        print("produto não encontrado, cadastre-o primeiro")  # produto precisa existir antes da saida
    elif quantidade > estoque[id]["quantidade"]:
        print("quantidade maior do que a quantidade em estoque")  # bloqueia saida maior que o saldo disponivel
    else:
        estoque[id]["quantidade"] -= quantidade  # subtrai a quantidade retirada do saldo atual
        print("confirmado a atualização no estoque")

        # monta o registro da movimentacao com data e responsavel
        nova_movimentacao = {
            "tipo": "saida",
            "produto": id,
            "quantidade": quantidade,
            "responsavel": responsavel,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        }
        movimentacao.append(nova_movimentacao)  # adiciona a movimentacao no historico


# Exibe todos os produtos cadastrados e a quantidade atual de cada um
def listar_estoque():
    for codigo, dados in estoque.items():
        print(f"o estoque atualmente tem {dados['quantidade']} {dados['nome']}")


# Exibe o historico completo de movimentacoes (entradas e saidas) registradas
def listar_movimentacao():
    for item in movimentacao:
        print(f"a movimentacao foi realizada em {item['tipo']} {item['produto']} {item['quantidade']} {item['responsavel']} {item['data']}")


# ---------------- TESTES DO SISTEMA ----------------
registrar_entrada("1", 5, "Emerson")     # entrada valida
registrar_saida("1", 10, "Carlos")       # saida valida
listar_movimentacao()
listar_estoque()

registrar_saida("1", 9999, "teste")      # teste proposital: saida maior que o estoque (deve ser bloqueada)