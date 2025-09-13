from socket import *
import random
import pickle

# ==============================
# Funções auxiliares RSA
# ==============================
def miller_rabin_test(n, k=40):
    if n in (2, 3):
        return True
    if n < 2 or n % 2 == 0:
        return False
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2
    for _ in range(k):
        a = random.randrange(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def gerar_primo(bits):
    while True:
        n = random.getrandbits(bits)
        n |= (1 << (bits - 1)) | 1  # garante que seja ímpar e com bit mais significativo 1
        if miller_rabin_test(n):
            return n

def egcd(a, b):
    if a == 0:
        return b, 0, 1
    g, y, x = egcd(b % a, a)
    return g, x - (b // a) * y, y

def modinv(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise Exception('Não existe inverso modular')
    return x % m

def decriptografar(cipher, d, N):
    """Aceita lista de inteiros ou único inteiro e retorna a string decriptada"""
    if isinstance(cipher, int):
        return chr(pow(cipher, d, N))
    if not isinstance(cipher, list):
        raise TypeError("Esperado uma lista de inteiros para decriptografar")
    return ''.join(chr(pow(c, d, N)) for c in cipher)

# ==============================
# Geração das chaves RSA
# ==============================
bitlen = 4096  # Cada primo terá 2048 bits
print("[Servidor] Gerando primos de 2048 bits cada (isso pode levar alguns segundos/minutos)...")
p = gerar_primo(bitlen // 2)
q = gerar_primo(bitlen // 2)
while q == p:
    q = gerar_primo(bitlen // 2)

N = p * q
phi = (p - 1) * (q - 1)
e = 65537
d = modinv(e, phi)

print(f"[Servidor] Chave pública gerada: e={e}, N ({N.bit_length()} bits)")
print("[Servidor] Aguardando primeira conexão...")

# ==============================
# Configuração do servidor (uma única conexão)
# ==============================
serverPort = 1300
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
serverSocket.bind(("", serverPort))
serverSocket.listen(1)  # aceita apenas 1 cliente por vez

connectionSocket, addr = serverSocket.accept()
print(f"\n[Servidor] Conectado com {addr}")

try:
    # Envia chave pública
    public_key = f"{e},{N}"
    connectionSocket.send(public_key.encode())

    # Recebe tamanho da mensagem
    tam_bytes = connectionSocket.recv(10)
    if not tam_bytes:
        print("[Servidor] Cliente não enviou tamanho. Encerrando.")
    else:
        tam = int(tam_bytes.decode())
        data = b""
        while len(data) < tam:
            packet = connectionSocket.recv(min(4096, tam - len(data)))
            if not packet:
                break
            data += packet

        # Desserializa mensagem
        try:
            mensagem_cifrada = pickle.loads(data)
            print("[DEBUG] Tipo recebido:", type(mensagem_cifrada))
            if isinstance(mensagem_cifrada, list):
                print("[DEBUG] Tamanho da lista:", len(mensagem_cifrada))
        except Exception as parse_err:
            print(f"[Servidor] Erro ao decodificar mensagem: {parse_err}")
            connectionSocket.send("Erro ao processar mensagem".encode())
        else:
            # Decriptografa
            mensagem = decriptografar(mensagem_cifrada, d, N)
            print("[Servidor] Mensagem decriptada:", mensagem)
            connectionSocket.send("Mensagem recebida e decriptada.".encode())

except Exception as ex:
    print(f"[Servidor] Erro: {ex}")
    try:
        connectionSocket.send(f"Erro no servidor: {ex}".encode())
    except:
        pass
finally:
    connectionSocket.close()
    serverSocket.close()
    print("[Servidor] Encerrado.")