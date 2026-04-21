# Casos de Teste - API de Usuários

## CT01 - Criar usuário com dados válidos
**Método:** POST /usuarios  
**Entrada:**
{
  "nome": "João",
  "email": "joao@email.com"
}

**Resultado esperado:**
- Status 201
- Mensagem de sucesso

---

## CT02 - Criar usuário com email duplicado
**Pré-condição:** usuário já cadastrado

**Resultado esperado:**
- Status 400
- Mensagem "Email já cadastrado"

---

## CT03 - Listar usuários
**Método:** GET /usuarios  

**Resultado esperado:**
- Status 200
- Lista de usuários

---

## CT04 - Atualizar usuário inexistente
**Método:** PUT /usuarios/999  

**Resultado esperado:**
- Status 404
- Mensagem "Usuário não encontrado"

---

## CT05 - Deletar usuário
**Método:** DELETE /usuarios/1  

**Resultado esperado:**
- Status 200
- Mensagem de sucesso