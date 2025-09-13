import pickle
from socket import *

def criptografar(mensagem, e, N):
    return [pow(ord(c), e, N) for c in mensagem]

# ==============================
# Configuração do cliente
# ==============================
serverName = "10.1.70.6"  # IP do servidor
serverPort = 1300
clientSocket = socket(AF_INET, SOCK_STREAM)

try:
    clientSocket.connect((serverName, serverPort))
except Exception as conn_err:
    print(f"[Cliente] Erro ao conectar: {conn_err}")
    exit(1)

# ==============================
# Passo 1: recebe chave pública
# ==============================
public_key = clientSocket.recv(65000).decode()
e, N = map(int, public_key.split(","))
print(f"[Cliente] Chave pública recebida: e={e}, N com {N.bit_length()} bits")

# ==============================
# Passo 2: criptografa a mensagem fixa
# ==============================
mensagem = "The information security is of significant importance to ensure the privacy of communications"
mensagem_cifrada = criptografar(mensagem, e, N)
print("[Cliente] Mensagem criptografada.")

# ==============================
# Passo 3: envia mensagem com pickle
# ==============================
mensagem_bytes = pickle.dumps(mensagem_cifrada)
tamanho_bytes = f"{len(mensagem_bytes):<10}".encode()
clientSocket.send(tamanho_bytes)
clientSocket.sendall(mensagem_bytes)
print("[Cliente] Mensagem enviada.")

# ==============================
# Passo 4: recebe resposta do servidor
# ==============================
resposta = clientSocket.recv(65000).decode()
print("[Cliente] Servidor respondeu:", resposta)

clientSocket.close()