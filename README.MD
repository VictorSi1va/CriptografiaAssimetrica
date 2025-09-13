# Criptografia RSA com Python 🔐

Um guia prático e descomplicado para entender a mágica por trás da segurança na internet, como em pagamentos online e mensagens seguras.

Neste exemplo, usamos dois programas, um **servidor** e um **cliente**, para simular uma comunicação 100% segura.

---

## 🧐 O que é Criptografia RSA?

A criptografia RSA é um sistema que garante que apenas a pessoa certa consiga ler uma mensagem. Para isso, ela usa um par de chaves que trabalham juntas:

> Imagine que você tem um cofre com uma fechadura especial. Você pode distribuir cópias da fechadura (aberta) para qualquer pessoa, mas só você tem a chave única que abre o cadeado.
>
> * A **fechadura aberta** é sua **🔑 Chave Pública**. Qualquer um pode usá-la para trancar uma mensagem para você.
> * A **chave única** é sua **🔒 Chave Privada**. Apenas você a possui e só ela pode abrir o que foi trancado com sua chave pública.

O segredo do sistema é que uma mensagem trancada com a chave pública só pode ser aberta com a chave privada correspondente.

---

## ⚙️ Como Nosso Código Funciona

Nossos arquivos, `Simple_tcpServer.py` e `Simple_tcpClient.py`, simulam exatamente esse processo.

### 🖥️ O Servidor (`Simple_tcpServer.py`)

O servidor é o dono do "cofre" e da chave secreta.

1.  **Gera as Chaves**: Primeiro, ele cria o par de chaves RSA: a **pública** e a **privada**. A chave privada é mantida em total segredo.
2.  **Disponibiliza a Chave Pública**: Quando o cliente se conecta, o servidor envia sua **chave pública** (a "fechadura aberta").
3.  **Decifra a Mensagem**: Ele recebe a mensagem trancada do cliente e usa sua **chave privada** secreta para abri-la, revelando o conteúdo original.

### 💻 O Cliente (`Simple_tcpClient.py`)

O cliente é quem deseja enviar uma mensagem segura para o servidor.

1.  **Pega a Chave Pública**: Ele se conecta ao servidor e recebe a **chave pública**.
2.  **Tranca a Mensagem**: Usa a chave pública do servidor para "trancar" (criptografar) sua mensagem.
3.  **Envia a Mensagem Segura**: Envia a mensagem já criptografada. Mesmo que alguém a intercepte no caminho, não conseguirá ler o conteúdo.
4.  **Recebe a Confirmação**: Aguarda o servidor confirmar que a mensagem foi recebida e decifrada com sucesso.

---

## 🚀 Como Usar na Prática

Siga os passos abaixo para ver a mágica acontecer.

### 📋 Pré-requisitos

* Você precisa ter o **Python** instalado no seu computador.

### ▶️ Passo a Passo

#### 1. Inicie o Servidor 🖥️

* Abra o seu Terminal (ou Prompt de Comando).
* Navegue até a pasta onde salvou os arquivos.
* Execute o comando:
    ```bash
    python Simple_tcpServer.py
    ```
* O servidor irá gerar as chaves e exibirá uma mensagem dizendo que está pronto e aguardando uma conexão.

#### 2. Inicie o Cliente 💻

* Abra **outro** Terminal.
* Navegue até a mesma pasta.

> 💡 **Atenção ao Endereço IP!**
> No arquivo `Simple_tcpClient.py`, você precisa ajustar a linha `serverName = "10.1.70.6"`.
> * Se o cliente e o servidor estiverem rodando na **mesma máquina**, teremos que utilizar o ip `127.0.0.1`.
> * Se estiverem em máquinas **diferentes na mesma rede**, você precisa colocar o endereço IP do computador onde o servidor está rodando.

* Execute o comando:
    ```bash
    python Simple_tcpClient.py
    ```

#### 3. Veja o Resultado! ✨

* **No terminal do cliente:** Você verá a mensagem original, a mensagem criptografada sendo enviada e a confirmação do servidor.
* **No terminal do servidor:** Você verá a mensagem criptografada que foi recebida e, em seguida, a mensagem original decifrada, provando que o processo funcionou perfeitamente!