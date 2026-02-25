import zmq
from time import sleep

context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://broker:5555")

while True:
    print("1 - Adicionar")
    print("2 - Remover")
    print("3 - Listar")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 0: break

    msg = ""
    if opcao == 1:
        tarefa = input("Digite a tarefa: ")
        msg = f"ADD|{tarefa}"
    elif opcao == 2:
        indice = input("Digite o índice para remover: ")
        msg = f"DEL|{indice}"
    elif opcao == 3:
        msg = "LIST|"
    
    if msg:
        socket.send_string(msg)
        resposta = socket.recv_string()
        print(f"\n[Servidor]: {resposta}")
