import zmq

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.connect("tcp://broker:5556")

tarefas = []

print("Tarefas no servidor")

while True:
    msg = socket.recv_string()
    comando, _, conteudo = msg.partition("|")
    
    resposta = ""
    if comando == "ADD":
        tarefas.append(conteudo)
        resposta = f"Tarefa '{conteudo}' adicionada com sucesso!"
    
    elif comando == "DEL":
        try:
            idx = int(conteudo)
            removida = tarefas.pop(idx)
            resposta = f"Tarefa '{removida}' removida!"
        except:
            resposta = "Erro: Índice inválido."
            
    elif comando == "LIST":
        if not tarefas:
            resposta = "A lista está vazia."
        else:
            resposta = "\n" + "\n".join([f"{i}: {t}" for i, t in enumerate(tarefas)])

    socket.send_string(resposta)
    print(f"Processado: {comando}")

