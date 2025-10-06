import socket
from utils.currency_utils import get_random_rate

HOST = "127.0.0.1"
PORT = 5005

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"Servidor UDP aguardando conexões em {HOST}:{PORT}...")

while True:
    data, addr = server_socket.recvfrom(1024)
    mensagem = data.decode()
    valor_str, moeda = mensagem.split()
    valor = float(valor_str)

    cotacao = get_random_rate(moeda)
    convertido = valor / cotacao

    resposta = f"Cotação: {cotacao:.2f} | Valor convertido: {convertido:.2f} {moeda.upper()}"
    server_socket.sendto(resposta.encode(), addr)
