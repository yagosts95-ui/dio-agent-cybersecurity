# 🛡️ DIO Agent — Especialização em Cibersegurança & AppSec

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **Cibersegurança e AppSec** (Análise de Vulnerabilidades, Tríade CID e MITRE ATT&CK) rodando via **Hermes**.

## 🎯 Sobre esta especialização

Este projeto adapta a arquitetura de contexto do DIO Agent (skills, base de conhecimento, persona e instruções em `AGENTS.md`) para transformar o agente em um mentor de cibersegurança capaz de:

- Analisar cenários e códigos vulneráveis com visão de **AppSec** e **Segurança Defensiva**;
- Investigar o contexto antes de sugerir comandos ou correções;
- Avaliar **impacto, probabilidade e severidade** de forma estruturada (com base na Tríade CID e MITRE ATT&CK);
- Orientar a mitigação passo a passo, mantendo o foco no aprendizado sem entregar respostas prontas.

## ⚙️ Como rodar o agente no harness

1. Clone este repositório e acesse a pasta do projeto (onde está o arquivo `AGENTS.md`):
   ```bash
   git clone https://github.com/yagosts95-ui/dio-agent-cybersecurity.git
   cd dio-agent-cybersecurity
   ```
2. Abra um terminal **dentro da pasta do projeto** e inicie o seu harness (como o **Hermes**, **Google Antigravity**, **Claude Code**, **Codex** ou **OpenCode**).
3. Converse naturalmente com o agente descrevendo um código ou cenário de laboratório.

---

## 📸 Evidências (Prática no Hermes)

### 1. Análise de código vulnerável (`agent/app.py` — SQL Injection / CWE-89)
O agente identificou a falha, explicou a exploração, mapeou técnicas do **MITRE ATT&CK** (`T1190` → `T1078`) e sugeriu a correção com consulta parametrizada:

![Análise de SQL Injection no Hermes](docs/images/sqli-analysis-hermes.jpg)

### 2. Validação pós-correção (mitigação confirmada)
Após a troca para consulta parametrizada (`?`), o agente executou uma nova varredura e validou o comportamento **Antes vs. Depois**:

![Validação da mitigação de SQL Injection no Hermes](docs/images/sqli-mitigated-validation.jpg)

### 3. Estruturação da Especialização (Skill, Conhecimento, Persona e AGENTS.md)
Registro da construção dos arquivos que ensinam o agente a atuar como mentor de cibersegurança:

- **Skill `vulnerability-analysis` (`README.MD` e `SKILL.md`):**
![README da skill vulnerability-analysis](docs/images/skill-vulnerability-analysis-readme.jpg)
![SKILL.md da skill vulnerability-analysis](docs/images/skill-vulnerability-analysis-skill.jpg)

- **Base de conhecimento (`agent/knowledge/security-basics.md`):**
![Base de conhecimento security-basics.md](docs/images/knowledge-security-basics.jpg)

- **Persona e registro de skills (`agent/persona.md` e `AGENTS.md`):**
![Especialização em Segurança no persona.md](docs/images/persona-security-specialization.jpg)
![Security Skills no AGENTS.md](docs/images/agents-security-skills.jpg)

### 4. Teste de Contexto (Servidor Ubuntu exposto na internet)
Ao receber um cenário aberto, o agente consultou `persona.md`, `security-basics.md` e `SKILL.md` e **perguntou o contexto e a autorização antes de sugerir qualquer comando**:

![Teste de contexto no Hermes](docs/images/context-questions-ubuntu.jpg)

### 5. Verificação de Credenciais Expostas (Skill Extra `secret-check`)
Validação da skill autoral `secret-check` identificando segredos *hardcoded* em Python, aplicando o Quadro Resumo de Risco e orientando o uso seguro de variáveis de ambiente (`.env`) e `.gitignore`:

![Teste da skill secret-check no Hermes](docs/images/secret-check-hermes.jpg)
---

## 📂 Arquivos criados e alterados

- `skills/vulnerability-analysis/` — skill de análise defensiva de vulnerabilidades (fluxo em 5 etapas: cenário, conceito, análise de risco com quadro resumo, melhoria segura e prevenção);
- `skills/secret-check/` — skill complementar para identificar credenciais expostas (*hardcoded*) no código e orientar o uso seguro de variáveis de ambiente (`.env`) e `.gitignore`;
- `agent/knowledge/security-basics.md` — base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, Tríade CID e boas práticas;
- `agent/persona.md` — adição da seção **Especialização em Segurança** e regras de resposta;
- `AGENTS.md` — inclusão da seção **Security Skills** referenciando `vulnerability-analysis` e `secret-check`;
- `agent/app.py` — laboratório prático de SQL Injection (CWE-89) mitigado com consulta parametrizada.
---

## ✨ Melhoria Própria Implementada

Para deixar a saída das análises mais clara e padronizada, incluí um **Quadro Resumo de Risco** ao final da etapa de análise de risco na skill `skills/vulnerability-analysis/SKILL.md`:

- **O que foi adicionado:** Uma tabela simples com 3 critérios (**Probabilidade**, **Impacto** e **Severidade Geral**) e uma justificativa curta para cada um.
- **Motivo:** Conectar na prática o conceito de risco da base `agent/knowledge/security-basics.md` (Probabilidade + Impacto) com o diagnóstico entregue ao estudante.

# 🤖 DIO Agent (Base Original)

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
