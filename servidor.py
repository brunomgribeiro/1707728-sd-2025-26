from xmlrpc.server import SimpleXMLRPCServer
from web3 import Web3

# 1. Ligar a rede Ethereum usando o provedor publico DRPC
url_provedor = 'https://eth.drpc.org'
w3 = Web3(Web3.HTTPProvider(url_provedor))

def get_balance(endereco):
    print(f"\n[Servidor] Recebi um pedido para o endereco: {endereco}")

    if not w3.is_address(endereco):
        print("[Servidor] Erro: Endereco invalido.")
        return "Erro: O endereco fornecido nao e valido. (Deve comecar por 0x e ter 42 caracteres)"

    try:
        # Formatar o endereco (exigencia tecnica da biblioteca web3)
        endereco_checksum = w3.to_checksum_address(endereco)

        # Consultar o saldo na blockchain
        print("[Servidor] A consultar a blockchain via DRPC...")
        saldo_wei = w3.eth.get_balance(endereco_checksum)

        # Converter de Wei para Ether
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
print(f"Ligacao Web3 configurada para: {url_provedor}")
servidor = SimpleXMLRPCServer((ip, porta), allow_none=True)

# Registar a funcao
servidor.register_function(get_balance, "obter_saldo")

print("A espera de pedidos da rede... (Pressione CTRL+C para parar)")
servidor.serve_forever()