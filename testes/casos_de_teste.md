# Casos de Teste - API de Usuários

---

## CT01 - Criar usuário com dados válidos

**ID:** CT01
**Funcionalidade:** Cadastro de usuário
**Método:** POST /usuarios

**Pré-condições:**

* API em execução
* Banco de dados disponível

**Dados de teste:**

```json
{
  "nome": "João",
  "email": "joao@email.com"
}
```

**Passos:**

1. Enviar requisição POST para `/usuarios`
2. Informar nome e email válidos
3. Submeter requisição

**Resultado esperado:**

* Status HTTP 201 (Created)
* Retornar mensagem de sucesso
* Usuário cadastrado corretamente no banco de dados

---

## CT02 - Criar usuário com email duplicado

**ID:** CT02
**Funcionalidade:** Cadastro de usuário
**Método:** POST /usuarios

**Pré-condições:**

* Já existe um usuário cadastrado com o email informado

**Dados de teste:**

```json
{
  "nome": "Maria",
  "email": "joao@email.com"
}
```

**Passos:**

1. Enviar requisição POST para `/usuarios`
2. Informar um email já cadastrado
3. Submeter requisição

**Resultado esperado:**

* Status HTTP 400 (Bad Request)
* Retornar mensagem: "Email já cadastrado"
* Nenhum novo usuário deve ser criado

---

## CT03 - Listar usuários

**ID:** CT03
**Funcionalidade:** Listagem de usuários
**Método:** GET /usuarios

**Pré-condições:**

* API em execução

**Passos:**

1. Enviar requisição GET para `/usuarios`

**Resultado esperado:**

* Status HTTP 200 (OK)
* Retornar lista de usuários em formato JSON
* Estrutura da resposta deve conter campos esperados (id, nome, email)

---

## CT04 - Atualizar usuário inexistente

**ID:** CT04
**Funcionalidade:** Atualização de usuário
**Método:** PUT /usuarios/{id}

**Pré-condições:**

* Não existe usuário com o ID informado

**Dados de teste:**

```json
{
  "nome": "Novo Nome",
  "email": "novo@email.com"
}
```

**Passos:**

1. Enviar requisição PUT para `/usuarios/999`
2. Informar dados válidos
3. Submeter requisição

**Resultado esperado:**

* Status HTTP 404 (Not Found)
* Retornar mensagem: "Usuário não encontrado"
* Nenhuma alteração deve ser realizada no banco

---

## CT05 - Deletar usuário existente

**ID:** CT05
**Funcionalidade:** Exclusão de usuário
**Método:** DELETE /usuarios/{id}

**Pré-condições:**

* Usuário com ID informado deve existir no banco

**Passos:**

1. Enviar requisição DELETE para `/usuarios/1`

**Resultado esperado:**

* Status HTTP 200 (OK)
* Retornar mensagem de sucesso
* Usuário deve ser removido do banco de dados

---

## CT06 - Criar usuário sem campo obrigatório (email)

**ID:** CT06
**Funcionalidade:** Cadastro de usuário
**Método:** POST /usuarios

**Pré-condições:**

* API em execução

**Dados de teste:**

```json
{
  "nome": "Carlos"
}
```

**Passos:**

1. Enviar requisição POST para `/usuarios` sem o campo email
2. Submeter requisição

**Resultado esperado:**

* Status HTTP 400 (Bad Request)
* Retornar mensagem de erro informando campo obrigatório ausente
* Usuário não deve ser criado

---

## CT07 - Criar usuário com JSON inválido

**ID:** CT07
**Funcionalidade:** Cadastro de usuário
**Método:** POST /usuarios

**Pré-condições:**

* API em execução

**Dados de teste:**

```
{
  "nome": "Ana",
  "email": "ana@email.com",
```

**Passos:**

1. Enviar requisição POST com JSON malformado
2. Submeter requisição

**Resultado esperado:**

* Status HTTP 400 (Bad Request)
* Retornar mensagem de erro de JSON inválido
* Nenhum usuário deve ser criado

---

## CT08 - Atualizar usuário com dados válidos

**ID:** CT08
**Funcionalidade:** Atualização de usuário
**Método:** PUT /usuarios/{id}

**Pré-condições:**

* Usuário existente no banco

**Dados de teste:**

```json
{
  "nome": "João Atualizado",
  "email": "joao_novo@email.com"
}
```

**Passos:**

1. Enviar requisição PUT para `/usuarios/1`
2. Informar novos dados válidos
3. Submeter requisição

**Resultado esperado:**

* Status HTTP 200 (OK)
* Retornar mensagem de sucesso
* Dados do usuário devem ser atualizados no banco

---
