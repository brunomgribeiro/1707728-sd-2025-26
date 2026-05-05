import xmlrpc.client

# Configuração do endereço e porta do Servidor RPC local
ip_servidor = "localhost"
porta = 8000
print(f"A ligar ao servidor em http://{ip_servidor}:{porta}...\n")

# Criação do canal de comunicação (Proxy) para executar funções remotas
servidor = xmlrpc.client.ServerProxy(f"http://{ip_servidor}:{porta}")

print("-" * 40)
print("   CONSULTA DE SALDOS ETHEREUM (RPC)")
print("-" * 40)

# Recolha do endereço
endereco_carteira = ""
while not endereco_carteira:
    endereco_carteira = input("Introduza o endereço Ethereum (ex: 0x123...): ")
    if not endereco_carteira:
        print("Aviso: O endereço não pode estar vazio. Tente novamente.\n")

print("\nA fazer chamada RPC ao servidor... aguarde.")

try:
    # Chama a função remota no servidor
    resultado = servidor.obter_saldo(endereco_carteira)

    # Apresentação do resultado devolvido pelo servidor
    print("\nResposta recebida do Servidor:")
    print(f"Saldo da conta: {resultado}")

except ConnectionRefusedError:
    # Tratamento de erro caso o utilizador se esqueça de ligar o servidor primeiro
    print("\nERRO: Não foi possível ligar ao servidor. Verifique se o servidor.py está a correr primeiro!")
except Exception as erro:
    # Apanha qualquer outro erro inesperado
    print(f"\nERRO DESCONHECIDO: {erro}")

