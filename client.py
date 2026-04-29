import xmlrpc.client


ip_servidor = "localhost"
porta = 8000
print(f"🔌 A ligar ao servidor em http://{ip_servidor}:{porta}...\n")
servidor = xmlrpc.client.ServerProxy(f"http://{ip_servidor}:{porta}")


print("-" * 40)
print("   CONSULTA DE SALDOS ETHEREUM (RPC)")
print("-" * 40)


endereco_carteira = input("Introduza o endereço Ethereum (ex: 0x123...): ")

print("\nA fazer chamada RPC ao servidor... aguarde.")

try:

    resultado = servidor.obter_saldo(endereco_carteira)

    print("\n Resposta recebida do Servidor:")
    print(f" Saldo da conta: {resultado}")

except ConnectionRefusedError:
    print("\n ERRO: Não foi possível ligar ao servidor. Verifique se o servidor.py está a correr primeiro!")
except Exception as erro:
    print(f"\n ERRO DESCONHECIDO: {erro}")