# Fundamentos de Segurança da Informação

Este documento serve como base conceitual para análises de vulnerabilidades, avaliação de riscos e recomendações defensivas.

## 1. Vulnerabilidade, Ameaça e Risco

* **Vulnerabilidade:** Fraqueza, falha ou configuração inadequada em um sistema, código, infraestrutura ou processo que pode ser explorada por um agente malicioso (ex.: consulta SQL montada por concatenação de strings).
* **Ameaça:** Qualquer agente, técnica ou evento com potencial para explorar uma vulnerabilidade e causar dano (ex.: um atacante enviando payloads de SQL Injection em um formulário de login).
* **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade combinada ao impacto que isso causaria ao sistema ou ao negócio. É o critério principal para priorizar correções.

---

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança deve avaliar qual pilar da tríade CIA está exposto:

* **Confidencialidade:** Garante que a informação seja acessada apenas por pessoas ou sistemas autorizados (ex.: impedir vazamento de dados de usuários ou credenciais).
* **Integridade:** Garante que os dados e o comportamento do sistema não sejam alterados, inseridos ou destruídos sem autorização (ex.: evitar bypass de autenticação ou adulteração de registros no banco).
* **Disponibilidade:** Garante que sistemas, serviços e dados estejam acessíveis e operacionais quando necessários para usuários legítimos (ex.: evitar exclusão de tabelas ou negação de serviço).

---

## 3. Avaliação de Impacto, Probabilidade e Severidade

Para classificar e priorizar cada achado de segurança:

* **Probabilidade:** Quão fácil ou viável é explorar a falha dado o contexto atual (exposição na internet, necessidade de autenticação prévia, complexidade do ataque).
* **Impacto:** Consequência técnica e de negócio caso a exploração ocorra (acesso não autorizado, perda de dados, indisponibilidade, comprometimento do servidor).
* **Severidade:** Nível resultante da combinação entre probabilidade e impacto (ex.: Baixa, Média, Alta ou Crítica), orientando a urgência da mitigação.

---

## 4. Boas Práticas Defensivas

* **Validação e sanitização de entradas:** Nunca confiar em dados enviados pelo usuário; validar tipo, formato e tamanho no lado do servidor.
* **Consultas parametrizadas (Prepared Statements):** Separar comandos SQL dos dados fornecidos pelo usuário para eliminar SQL Injection.
* **Princípio do menor privilégio:** Conceder a usuários, aplicações e serviços apenas as permissões estritamente necessárias para operar.
* **Proteção de credenciais e segredos:** Armazenar senhas com algoritmos de hash seguros (com salt) e nunca manter chaves ou senhas hardcoded no código-fonte.
* **Redução da superfície de ataque:** Manter portas, serviços e dependências atualizados, desativando tudo o que não for essencial.
* **Tratamento seguro de erros:** Evitar exibir mensagens técnicas detalhadas ou stack traces ao usuário final que revelem a estrutura interna da aplicação.