from xmlrpc.server import SimpleXMLRPCServer
from web3 import Web3

# 1. Ligar à rede Ethereum usando o provedor público da Ankr
url_provedor = 'https://eth.drpc.org'
w3 = Web3(Web3.HTTPProvider(url_provedor))


def get_balance(endereco):
    print(f"\n[Servidor] Recebi um pedido para o endereço: {endereco}")

    if not w3.is_address(endereco):
        print("[Servidor] Erro: Endereço inválido.")
        return "Erro: O endereço fornecido não é válido. (Deve começar por 0x e ter 42 caracteres)"

    try:
        # 2. Formatar o endereço (exigência técnica da biblioteca web3)
        endereco_checksum = w3.to_checksum_address(endereco)

        print("[Servidor] A consultar a blockchain via Ankr...")
        saldo_wei = w3.eth.get_balance(endereco_checksum)

        # 4. Converter
        saldo_ether = w3.from_wei(saldo_wei, 'ether')

        resposta = f"{saldo_ether} ETH"
        print(f"[Servidor] A enviar resposta ao cliente: {resposta}")
        return resposta

    except Exception as e:
        print(f"[Servidor] Erro na consulta: {e}")
        return f"Erro ao consultar a blockchain: {str(e)}"


# Configurar e arrancar o Servidor RPC
ip = "localhost"
porta = 8000

print(f"Servidor RPC a iniciar em {ip}:{porta}...")
print(f"Ligação Web3 configurada para: {url_provedor}")
servidor = SimpleXMLRPCServer((ip, porta), allow_none=True)

# Registar a função
servidor.register_function(get_balance, "obter_saldo")

print("À espera de pedidos da rede... (Pressiona CTRL+C para parar)")
servidor.serve_forever()
