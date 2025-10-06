import sys
import subprocess

def main():
    if len(sys.argv) < 3:
        print("Uso: python run.py <protocolo> <tipo>")
        print("Exemplo: python run.py udp servidor")
        print("          python run.py udp cliente")
        print("          python run.py tcp servidor")
        print("          python run.py tcp cliente")
        sys.exit(1)

    protocolo = sys.argv[1].lower()
    tipo = sys.argv[2].lower()

    caminhos = {
        ("udp", "servidor"): "udp.servidor_udp",
        ("udp", "cliente"): "udp.cliente_udp",
        ("tcp", "servidor"): "tcp.servidor_tcp",
        ("tcp", "cliente"): "tcp.cliente_tcp"
    }

    modulo = caminhos.get((protocolo, tipo))
    if not modulo:
        print("Erro: combinação inválida de protocolo/tipo.")
        sys.exit(1)

    print(f"Executando {modulo}...\n")
    subprocess.run(["python", "-m", modulo])

if __name__ == "__main__":
    main()
