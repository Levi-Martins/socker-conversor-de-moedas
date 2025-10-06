import socket
from utils.currency_utils import get_random_rate

HOST = "127.0.0.1"
PORT = 5006

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Servidor TCP aguardando conexões em {HOST}:{PORT}...")

while True:
    conn, addr = server_socket.accept()
    print(f"Conexão estabelecida com {addr}")
    while True:
        data = conn.recv(1024)
        if not data:
            break
        mensagem = data.decode()
        valor_str, moeda = mensagem.split()
        valor = float(valor_str)

        cotacao = get_random_rate(moeda)
        convertido = valor / cotacao

        resposta = f"Cotação: {cotacao:.2f} | Valor convertido: {convertido:.2f} {moeda.upper()}"
        conn.sendall(resposta.encode())
    conn.close()
