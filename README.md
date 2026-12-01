# poo-serializacao

# Exercício: Cadastro de produtos
Desenvolva um script em Python utilizando Programação Orientada a Objetos (POO) que represente os produtos de uma loja e permita salvar (serializar) e recuperar (desserializar) seus dados em um arquivo.

# Requisitos:

#### 1. Criar uma classe `Produto` com os atributos `nome`, `preco` e `quantidade`.
#### 2. Criar um objeto da classe `Produto`.
#### 3. Serializar os atributos do objeto para JSON.
#### 4. Salvar os dados em um arquivo chamado `produto.json`.
#### 5. Ler o arquivo e desserializar os dados.
#### 6. Criar um novo objeto `Produto` com os dados recuperados.
#### 7. Exibir os dados do objeto reconstruído.

---

### Questões para responder:
- Qual é a diferença entre serialização e desserialização?

    R: Serialização é o processo de converter um objeto em memória (com seus atributos e estado) para um formato padronizado que pode ser armazenado ou transmitido, como JSON, XML ou bytes. Desserialização é o processo inverso: ler os dados nesse formato armazenado ou transmitido e convertê-los novamente em estruturas de dados ou objetos utilizáveis em memória pela aplicação.

- Qual é a vantagem de salvar os dados em um arquivo?

    R: A principal vantagem é a persistência dos dados, garantindo que as informações não sejam perdidas quando o programa encerra sua execução ou o computador é desligado. Além disso, permite recuperar o estado posteriormente, realizar backups e compartilhar os dados entre diferentes execuções ou sistemas.

- O objeto recuperado é necessariamente a mesma instância do objeto original? Justifique.

    R: Não. Ao desserializar os dados e instanciar novamente a classe `Produto`, um novo objeto é criado em outro endereço de memória. Embora possua os mesmos valores nos atributos (estado equivalente), trata-se de uma instância distinta do objeto original (em Python, `produto_original is produto_reconstruido` retorna `False`).

- Em que situação real uma aplicação precisaria serializar objetos?

    R: Em situações como envio e recebimento de dados em APIs REST (convertendo objetos em JSON na comunicação entre cliente e servidor), armazenamento de configurações ou dados em arquivos e bancos NoSQL, uso de cache distribuído (como Redis), troca de mensagens em filas (como RabbitMQ ou Kafka) e salvamento de estado de sessões ou progresso de usuários.
