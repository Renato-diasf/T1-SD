import zmq
import threading

context = zmq.Context()

# ===== CONFIG =====
nome = input("Digite seu nome: ")
sala = input("Digite a sala (A, B, C...): ")

# ===== SOCKET DE ENVIO =====
publisher = context.socket(zmq.PUB)
publisher.connect("tcp://localhost:5555")

# ===== SOCKET DE RECEBIMENTO =====
subscriber = context.socket(zmq.SUB)
subscriber.connect("tcp://localhost:5556")

# Inscreve na sala (tópico)
subscriber.setsockopt_string(zmq.SUBSCRIBE, sala)

print(f"Conectado à sala {sala}...")

# =========================
# THREAD DE RECEBIMENTO
# =========================
def receber():
    while True:
        try:
            mensagem = subscriber.recv_string()
            topico, conteudo = mensagem.split("|", 1)

            # Não mostrar própria mensagem
            if not conteudo.startswith(nome + ":"):
                print("\n" + conteudo)
        except:
            break

# =========================
# THREAD DE ENVIO
# =========================
def enviar():
    while True:
        texto = input()
        mensagem = f"{sala}|{nome}: {texto}"
        publisher.send_string(mensagem)

# =========================
# START
# =========================
threading.Thread(target=receber, daemon=True).start()
threading.Thread(target=enviar, daemon=True).start()

# Mantém o programa vivo
while True:
    pass