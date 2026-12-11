# DIO Agent — Especialização em Segurança da Informação (AppSec)

## 1. Visão geral e objetivo

Este projeto registra uma especialização do **DIO Agent** (executado via **Hermes**) para atuar como mentor e analista de Segurança da Informação, com foco em **AppSec** e análise de vulnerabilidades.

A especialização foi feita **sem retreinar o modelo base**. Em vez disso, o comportamento do agente foi direcionado por meio de:

- **Engenharia de contexto** (instruções e regras no `AGENTS.md`);
- **Base conceitual** de segurança (`agent/knowledge/security-basics.md`);
- **Persona** ajustada para postura de mentor em segurança (`agent/persona.md`);
- **Skills** com fluxo operacional defensivo (em especial `skills/vulnerability-analysis/`).

O foco é **estritamente defensivo**: identificar falhas, avaliar risco com base em contexto, orientar correções seguras e validar mitigação, sem fornecer exploits ou payloads prontos para uso ofensivo.

## 2. Arquivos criados e alterados

- `app.py` — exemplo de código em Python/SQLite usado nos testes de análise (versão vulnerável e versão corrigida).
- `agent/persona.md` — persona do agente, incluindo a especialização em segurança e postura de mentor.
- `agent/knowledge/security-basics.md` — base conceitual (vulnerabilidade, ameaça, risco, Tríade CIA, avaliação de risco e boas práticas defensivas).
- `AGENTS.md` — instruções centrais do agente, com registro da skill de análise de vulnerabilidades.
- `skills/vulnerability-analysis/SKILL.md` — roteiro operacional da skill de análise de vulnerabilidades.
- `skills/vulnerability-analysis/README.md` — documentação humana da skill.
- `imagens/` — evidências em capturas de tela usadas neste README.

## 3. Como executar

1. Clone o repositório:
   ```bash
   git clone <URL_DO_REPOSITORIO>
   ```
2. Entre na pasta raiz do projeto:
   ```bash
   cd dio-agent
   ```
3. Inicie o Hermes no terminal:
   ```bash
   hermes
   ```

> Pré-requisito: ter o Hermes instalado e configurado no ambiente. Com o projeto aberto, o agente carrega as instruções do `AGENTS.md` e os arquivos de contexto/skills deste repositório.

## 4. Evidências passo a passo

### Etapa 1 — SQL Injection em `app.py` e mitigação

**Código inicial com concatenação na query (vulnerável):**

![Código inicial vulnerável em app.py](imagens/app_teste_falha.PNG)

**Prompt de análise AppSec, exploração, MITRE ATT&CK e correção:**

![Prompt 1 solicitando análise de segurança](imagens/prompt_1.PNG)

**Resposta identificando SQL Injection (CWE-89), MITRE ATT&CK (T1190) e correção com parâmetros:**

![Resposta 1 com identificação da vulnerabilidade e correção](imagens/resp_1.PNG)

**Código corrigido com consulta parametrizada e `try/finally`:**

![Código corrigido em app.py](imagens/app_teste_concertado.PNG)

### Etapa 2 — Criação e revisão da skill `vulnerability-analysis`

**Prompt pedindo revisão de ambiguidades no `SKILL.md`:**

![Prompt 2 pedindo revisão de ambiguidades](imagens/prompt_2.PNG)

**Dúvida do agente na Etapa 1 sobre análise com código vs. sem código:**

![Resposta 2 com dúvida sobre o fluxo da Etapa 1](imagens/resp_2.PNG)

**Definição da regra de achado preliminar vs. coleta de contexto antes de fechar risco ou sugerir comandos:**

![Prompt 3 definindo a regra de achado preliminar](imagens/prompt_3.PNG)

**Confirmação da atualização em `SKILL.md`:**

![Resposta 3 confirmando a atualização](imagens/resp_3.PNG)

**Diff mostrando as alterações aplicadas em `skills/vulnerability-analysis/SKILL.md`:**

![Diff das alterações no SKILL.md](imagens/resp_alteration_3.PNG)

### Etapa 3 — Teste de laboratório (Servidor Ubuntu exposto)

**Cenário de servidor Ubuntu de laboratório exposto na internet:**

![Prompt 4 com cenário do servidor Ubuntu exposto](imagens/prompt_4.PNG)

**Primeira pergunta de contexto sobre serviços e portas:**

![Resposta 4 perguntando sobre serviços e portas](imagens/resp_4.PNG)

**Contexto das portas 22 (SSH por senha), 80 (HTTP sem TLS) e 3306 (MySQL sem firewall):**

![Prompt 5 com contexto das portas e serviços](imagens/prompt_5.PNG)

**Segunda pergunta de contexto sobre restrição da porta 3306:**

![Resposta 5 perguntando sobre restrição do MySQL](imagens/resp_5.PNG)

**Confirmação de restrição do MySQL e solicitação da análise completa:**

![Prompt 6 confirmando restrição e pedindo análise completa](imagens/prompt_6.PNG)

**Análise estruturada de impacto, probabilidade, severidade e Tríade CIA:**

![Resposta 6 com análise estruturada de risco e CIA](imagens/resp_6.PNG)

**MITRE ATT&CK (T1110.001 / T1190), ordem recomendada de mitigação e validação:**

![Continuação da resposta 6 com MITRE ATT&CK e mitigação](imagens/resp_continuation_6.PNG)

## 5. Melhoria implementada

Foi adotado um **formato padronizado de avaliação de risco** para tornar as análises comparáveis e consistentes entre cenários (código e infraestrutura):

- **Impacto**: `[Baixo | Médio | Alto | Crítico]` — justificativa técnica e de negócio.
- **Probabilidade**: `[Baixa | Média | Alta]` — justificativa baseada em exposição e complexidade de exploração.
- **Severidade**: `[Baixa | Média | Alta | Crítica]` — síntese do risco resultante (combinação de impacto e probabilidade).
- **Tríade CIA**: indicação explícita de quais pilares são afetados (**Confidencialidade**, **Integridade**, **Disponibilidade**).
- **Validação**: orientação de como confirmar, em ambiente de laboratório, que a mitigação realmente eliminou a vulnerabilidade.

Esse formato foi incorporado à skill `skills/vulnerability-analysis/SKILL.md` e sustentado pela base conceitual em `agent/knowledge/security-basics.md`, garantindo que o agente colete contexto antes de fechar risco e que a resposta final seja defensiva, rastreável e acionável.
