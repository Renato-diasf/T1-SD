import zmq

context = zmq.Context()

# Socket que recebe mensagens dos clientes (publishers)
frontend = context.socket(zmq.XSUB)
frontend.bind("tcp://*:5555")

# Socket que envia mensagens para clientes (subscribers)
backend = context.socket(zmq.XPUB)
backend.bind("tcp://*:5556")

print("Broker rodando...")
print("Recebendo em 5555 e enviando em 5556")

# Proxy (repasse automático)
zmq.proxy(frontend, backend)
