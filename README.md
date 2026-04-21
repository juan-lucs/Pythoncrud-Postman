# API CRUD de Usuários (Flask + SQLite)

## Descrição

Este projeto é uma API REST simples para gerenciamento de usuários, desenvolvida com Flask e SQLite. Permite criar, listar, atualizar e deletar usuários.

---

## Tecnologias utilizadas

* Python
* Flask
* SQLite
* Flask-CORS

---

## Estrutura do projeto

```
.
├── app.py
├── codigo/
│   ├── banco.py
│   └── funcoes.py
├── usuarios.db
├── testes/
    └──casos_de_teste.md
├── Postman/
    └──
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

### 3. Ativar ambiente

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install flask flask-cors
```

### 5. Rodar aplicação

```bash
python app.py
```

Servidor rodará em:

```
http://127.0.0.1:5000
```

---

## Endpoints

### Criar usuário

**POST /usuarios**

```json
{
  "nome": "João",
  "email": "joao@email.com"
}
```

---

### Listar usuários

**GET /usuarios**

---

### Atualizar usuário

**PUT /usuarios/{id}**

```json
{
  "nome": "Novo Nome",
  "email": "novo@email.com"
}
```

---

### Deletar usuário

**DELETE /usuarios/{id}**

---

## Tratamento de erros implementado

* JSON inválido
* Campos obrigatórios ausentes
* Email duplicado
* Usuário não encontrado

---

## Testando no Postman

### Headers obrigatórios:

```
Content-Type: application/json
```
## Testes realizados

- Testes manuais via Postman
- Testes de cenários positivos e negativos
- Validação de status HTTP
- Teste de integridade (email duplicado)
- Testes de endpoints REST (GET, POST, PUT, DELETE)


### Testes sugeridos:

1. Criar usuário
2. Tentar criar com email duplicado
3. Listar usuários
4. Atualizar usuário inexistente
5. Deletar usuário

---

## Melhorias futuras

* Validação de email
* Autenticação (JWT)
* Deploy (Render / Railway)

---

## Juan

Projeto desenvolvido para aprendizado de APIs REST com Flask e para teste no POSTMAN.