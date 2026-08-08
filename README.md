# API CRUD de Usuários (Flask + SQLite)

## Descrição

Este projeto é uma API REST para gerenciamento de usuários, desenvolvida com **Flask** e **SQLite**.

A API permite criar, listar, atualizar e deletar usuários, além de realizar validações como **verificação do formato do e-mail** e **impedimento de cadastro de e-mails duplicados**.

---

## Tecnologias utilizadas

* Python
* Flask
* SQLite
* Flask-CORS
* email-validator
* Postman

---

## Estrutura do projeto

```text
.
├── app.py
├── codigo/
│   ├── banco.py
│   └── funcoes.py
├── usuarios.db
├── testes/
│   └── casos_de_teste.md
├── Postman/
└── README.md
```

---

## Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repositorio
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar o ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install flask flask-cors email-validator
```

### 5. Rodar a aplicação

```bash
python app.py
```

O servidor será iniciado em:

```text
http://127.0.0.1:5000
```

---

## Endpoints

### Criar usuário

**POST `/usuarios`**

Exemplo de requisição:

```json
{
  "nome": "João",
  "email": "joao@email.com"
}
```

Ao cadastrar um usuário, o e-mail informado é validado utilizando a biblioteca `email-validator`.

E-mails com formato inválido não são aceitos pela API.

---

### Listar usuários

**GET `/usuarios`**

Retorna a lista de usuários cadastrados.

---

### Atualizar usuário

**PUT `/usuarios/{id}`**

Exemplo de requisição:

```json
{
  "nome": "Novo Nome",
  "email": "novo@email.com"
}
```

---

### Deletar usuário

**DELETE `/usuarios/{id}`**

Remove o usuário correspondente ao ID informado.

---

## Validações e tratamento de erros

A API possui tratamento para os seguintes cenários:

* JSON inválido
* Campos obrigatórios ausentes
* Formato de e-mail inválido
* E-mail já cadastrado
* Usuário não encontrado

A validação do formato dos e-mails é realizada com a biblioteca `email-validator`.

---

## Testando no Postman

Para requisições que enviam JSON, utilize o header:

```text
Content-Type: application/json
```

### Testes realizados

* Testes manuais via Postman
* Testes de cenários positivos e negativos
* Validação de status HTTP
* Validação de formato de e-mail
* Tentativa de cadastro com e-mail inválido
* Teste de integridade com e-mail duplicado
* Testes dos endpoints REST (`GET`, `POST`, `PUT` e `DELETE`)

### Exemplos de cenários de teste

1. Criar usuário com dados válidos
2. Tentar criar usuário com e-mail inválido
3. Tentar criar usuário com e-mail duplicado
4. Listar usuários
5. Atualizar usuário
6. Atualizar usuário inexistente
7. Deletar usuário
8. Tentar deletar usuário inexistente

---

## Melhorias futuras

* Autenticação com JWT
* Testes automatizados
* Uso de `requirements.txt` para gerenciamento das dependências
* Deploy da API

---

## Sobre o projeto

Projeto desenvolvido com o objetivo de praticar conceitos de **APIs REST**, **Flask**, **SQLite**, validação de dados e testes de API utilizando **Postman**.
