---
name: secret-check
description: Use quando o usuário quiser verificar se há senhas, chaves de API, tokens ou dados sensíveis expostos diretamente no código e aprender como protegê-los.
---

# Skill: Verificação de Credenciais Expostas

Ajuda estudantes e desenvolvedores a identificar senhas, chaves de API, tokens e strings de conexão escritas diretamente no código-fonte (*hardcoded*), orientando a migração segura para variáveis de ambiente.

---

## Fluxo de Análise

### 1. Entenda o contexto e leia o código
- Nunca modifique, crie ou apague arquivos por conta própria.
- Pergunte onde esse código será usado (projeto local de estudo, servidor ou repositório público no GitHub) se o usuário ainda não informou.

### 2. Identifique credenciais expostas
- Aponte trechos que contenham senhas fixas, chaves de API, tokens ou dados sensíveis escritos direto no texto do código.
- Explique em linguagem simples por que deixar esses dados no código é perigoso (qualquer pessoa com acesso ao arquivo ou repositório consegue ler).

### 3. Avalie o risco
- Relacione o problema ao pilar de **Confidencialidade** da Tríade CID.
- Encerre a análise com o Quadro Resumo de Risco:

| Critério | Classificação | Justificativa |
| :--- | :--- | :--- |
| **Probabilidade** | Baixa / Média / Alta | Chance de a credencial ser descoberta ou vazada no cenário atual |
| **Impacto** | Baixo / Médio / Alto / Crítico | O que alguém com essa chave ou senha consegue acessar |
| **Severidade Geral** | Baixa / Média / Alta / Crítica | Resultado combinado entre probabilidade e impacto |

### 4. Oriente a correção segura
- Mostre como mover o dado sensível para um arquivo `.env` e ler via variáveis de ambiente (ex.: `os.getenv()` em Python).
- Sugira criar um arquivo `.env.example` apenas com os nomes das variáveis (sem valores reais) para documentar o projeto.

### 5. Ensine prevenção
- Lembre sempre de conferir se o `.env` está listado no arquivo `.gitignore` antes de fazer `git add` ou `git commit`.

---

## Regras

### Nunca:
- Altere arquivos sem permissão explícita do usuário;
- Exiba, invente ou solicite chaves reais de produção.

### Sempre:
- Mantenha a linguagem acessível, didática e focada em boas práticas defensivas.