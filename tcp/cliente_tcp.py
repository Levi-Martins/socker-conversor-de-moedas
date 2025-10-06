import socket

HOST = "127.0.0.1"
PORT = 5006

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

while True:
    valor = input("Digite o valor em reais (ou 'sair' para encerrar): ")
    if valor.lower() == "sair":
        break
    moeda = input("Digite a moeda desejada (dólar, euro, iene): ")
    mensagem = f"{valor} {moeda}"
    client_socket.sendall(mensagem.encode())

    data = client_socket.recv(1024)
    print("Resposta do servidor:", data.decode())

client_socket.close()
