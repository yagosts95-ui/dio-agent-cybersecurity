# Skill: Verificação de Credenciais Expostas (`secret-check`)

Habilidade complementar criada para ajudar a identificar senhas, tokens e chaves de API escritas diretamente no código (*hardcoded*) antes que o projeto seja enviado para um repositório remoto.

## Quando usar

Acione o agente pedindo ajuda para revisar segredos ou credenciais no código. Exemplos de prompts:

- *"Pode verificar se tem alguma senha ou chave exposta neste código?"*
- *"Como tiro a minha chave de API de dentro do arquivo Python?"*
- *"Revise este trecho antes de eu subir para o GitHub."*

## O que a skill entrega

1. **Identificação clara** de dados sensíveis expostos no código;
2. **Análise de risco** ligada à Confidencialidade (Tríade CID) com o **Quadro Resumo de Risco**;
3. **Orientação passo a passo** para uso de arquivo `.env`, variáveis de ambiente e proteção no `.gitignore`.