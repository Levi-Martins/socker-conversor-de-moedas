# 💱 Conversor de Moedas com Sockets (TCP e UDP)

Este projeto implementa uma aplicação cliente-servidor para conversão de moedas utilizando sockets **TCP** e **UDP** em Python. O cliente envia um valor em Reais (BRL) e a moeda de destino (Dólar, Euro ou Iene), e o servidor retorna o valor convertido com base em uma cotação gerada dinamicamente.

Para facilitar o uso, um script `run.py` foi criado para executar os servidores e clientes de forma centralizada, sem a necessidade de navegar entre pastas.
---

## 🗂️ Estrutura do Projeto

```
socket-conversor-moedas/
│
├── tcp/
│   ├── cliente_tcp.py
│   └── servidor_tcp.py
│
├── udp/
│   ├── cliente_udp.py
│   └── servidor_udp.py
│
├── utils/
│   └── currency_utils.py
│
├── run.py
└── README.md
```

- `tcp/`: Contém os scripts para o cliente e servidor TCP.
- `udp/`: Contém os scripts para o cliente e servidor UDP.
- `utils/`: Módulo com funções auxiliares, como a geração de cotações.
- `run.py`: Ponto de entrada para executar a aplicação de forma simplificada.

---

## ▶️ Como Executar

Para rodar a aplicação, você precisará de dois terminais: um para o **servidor** e outro para o **cliente**.

⚠️ **Importante:** O servidor deve ser iniciado antes do cliente para que a conexão possa ser estabelecida.

### 1. Inicie o Servidor (em um terminal)

Escolha o protocolo que deseja usar:

**Servidor TCP:**
```bash
python run.py tcp servidor
```

**Ou o Servidor UDP:**
```bash
python run.py udp servidor
```

### 2. Inicie o Cliente (em outro terminal)

Após o servidor estar em execução, inicie o cliente correspondente:

**Cliente TCP:**
```bash
python run.py tcp cliente
```

**Ou o Cliente UDP:**
```bash
python run.py udp cliente
```