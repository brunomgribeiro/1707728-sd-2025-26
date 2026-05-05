# Trabalho Prático: Sistemas Distribuídos - Consulta de Saldos Ethereum (RPC)

**Autor:** Bruno Ribeiro - 1707728
**Data:** 6 de Maio de 2026

---

## 1. Descrição do Trabalho

O presente trabalho prático consiste no desenvolvimento de um sistema distribuído focado na integração com a tecnologia Web3. O objetivo principal foi criar uma aplicação capaz de consultar e devolver o saldo real de qualquer carteira da rede blockchain Ethereum. 

Para isso, estabeleceu-se uma ponte de comunicação remota entre um cliente local e um servidor, utilizando o protocolo **XML-RPC**, que por sua vez comunica com a rede Ethereum através de um provedor de nós públicos (DRPC) via JSON-RPC.

### Arquitetura do Sistema
A arquitetura do sistema baseia-se no modelo clássico Cliente-Servidor e opera em três camadas distintas:
1. **Camada de Apresentação (Cliente):** Onde o utilizador interage com o sistema, inserindo o endereço da carteira no terminal.
2. **Camada de Processamento (Servidor RPC):** Atua como intermediário. Recebe o pedido do cliente via rede local, processa a formatação técnica do endereço e faz a chamada à blockchain.
3. **Camada de Dados (Blockchain / Nó DRPC):** A rede Ethereum descentralizada, acedida através de uma API HTTP providenciada pelo serviço DRPC, que detém o estado atualizado de todos os saldos.

---

## 2. Implementação do Trabalho

A implementação foi concretizada na linguagem Python, dividida em dois componentes principais:

### O Servidor (`servidor.py`)
O servidor foi implementado recorrendo à biblioteca nativa `xmlrpc.server`. Para a comunicação com a rede blockchain, utilizou-se a biblioteca `web3`. O fluxo de implementação segue estes passos:
* **Conexão Web3:** Estabelece-se ligação ao nó HTTP do DRPC.
* **Validação e Sanitização:** A função principal **get_balance** verifica primeiramnete se o endereço é válido e formata-o com o mecanismo de Checksum (`w3.to_checksum_address`), uma exigência de segurança da biblioteca Web3.
* **Consulta e Conversão:** O servidor obtém o saldo em Wei e converte-o para Ether antes de o devolver ao cliente.
* **Exposição RPC:** O servidor é instanciado no **localhost (porta 8000)** e a função é registada e exposta publicamente com o nome **obter_saldo**.

### O Cliente (`client.py`)
O cliente atua como o consumidor do serviço, implementado com a biblioteca `xmlrpc.client`. 
* **Interface e Validação:** Implementou-se um ciclo para garantir que o sistema não processa pedidos vazios.
* **Comunicação Remota:** Através de um `ServerProxy`, o cliente invoca a função remota **obter_saldo** como se esta estivesse a correr localmente.
* **Tolerância a Falhas:** O código engloba blocos `try/except` para capturar e tratar graciosamente exceções de conexão, alertando o utilizador caso o servidor não esteja ativo (ConnectionRefusedError)..

---

## 3. Funcionamento do Trabalho

**Passo 1: Arranque do Servidor**
A execução inicia-se pelo arranque do servidor, que indica a porta em que se encontra à escuta e confirma a ligação ao provedor Web3.
![imagem1.png](Imagens/imagem1.png)

**Passo 2: Execução do Cliente**
O utilizador introduz o endereço Ethereum. Após a inserção, o cliente realiza a chamada RPC e o valor em Ether é apresentado.
![imagem2.png](Imagens/imagem2.png)

**Passo 3: Tratamento de Erros**
O sistema deteta inputs inválidos e protege-se contra falhas de comunicação, emitindo avisos no terminal sem quebrar a execução.
![imagem3.png](Imagens/imagem3.png)

---

## 4. Conclusão e Trabalho Futuro

**Conclusão**
O trabalho permitiu consolidar na prática os conceitos teóricos da unidade curricular Sistemas Distribuídos e chamadas remotas de procedimentos (RPC). Foi possível implementar com sucesso um sistema funcional que ultrapassa as barreiras da máquina local, comunicando não só entre dois processos locais (Cliente e Servidor), mas integrando também uma arquitetura global e descentralizada (Blockchain Ethereum via Web3).

**Trabalho Futuro**
* Desenvolvimento de uma Interface Gráfica de Utilizador (GUI) para substituir o terminal.
* Expansão da lógica de servidor para consultar o histórico de transações de uma conta.

---

## Bibliografia
* [1] Python Software Foundation, "xmlrpc.server — Basic XML-RPC server", Python 3.12 Documentation.
* [2] Python Software Foundation, "xmlrpc.client — XML-RPC client access", Python 3.12 Documentation.
* [3] Web3.py, "Web3.py Documentation", Ethereum Foundation.
* [4] DRPC, "Public Ethereum RPC Nodes", DRPC Official Platform.