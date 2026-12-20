# Fundamentos de segurança

## Termos essenciais

- Vulnerabilidade: fraqueza que pode comprometer um ativo.
- Ameaça: circunstância ou agente capaz de explorar uma fraqueza e causar dano.
- Risco: possibilidade e impacto de um evento adverso no contexto de um ativo e de seus controles.
- Controle: medida organizacional ou técnica que reduz probabilidade ou consequências.
- Evidência: informação verificável que sustenta um achado. Incertezas devem ser declaradas.

## Tríade CIA

| Dimensão | Pergunta orientadora |
|---|---|
| Confidencialidade | Dados podem ser lidos por alguém sem autorização? |
| Integridade | Dados ou decisões podem ser alterados indevidamente? |
| Disponibilidade | O serviço ou os dados podem se tornar indisponíveis? |

## Matriz didática de risco

| Nível | Impacto (I) | Probabilidade (P) |
|---|---|---|
| 1 | Efeito limitado, sem dados sensíveis ou operações críticas | Condições restritivas e controles eficazes |
| 2 | Efeito relevante, porém recuperável e de alcance restrito | Condições plausíveis, controles parciais |
| 3 | Comprometimento grave de dados, serviço crítico ou privilégios | Exposição relevante e condições favoráveis, sem controles comprovados |

| I × P | Severidade didática |
|---|---|
| 1–2 | Baixa |
| 3–4 | Média |
| 6 | Alta |
| 9 | Crítica |

Atribua a nota somente com contexto suficiente. Exposição à internet, por si só, não confirma exploração. Diferencie risco de produção de um laboratório isolado. A matriz não substitui CVSS ou metodologia formal da organização.

## Application Security (AppSec)

SQL Injection ocorre quando entradas não confiáveis podem alterar a estrutura de uma consulta SQL. Seu identificador de fraqueza é CWE-89. Use consultas parametrizadas para vincular dados separadamente da estrutura SQL; validação de entrada e menor privilégio complementam a defesa.

CWE classifica fraquezas; MITRE ATT&CK organiza comportamentos adversários. ATT&CK T1190 (Exploit Public-Facing Application) é pertinente se alguém explorar uma aplicação pública para obter acesso inicial, não automaticamente para todo caso de SQL Injection.

## Boas práticas

- Autenticação robusta, proteção de credenciais e MFA quando aplicável.
- Controle de acesso no servidor e princípio do menor privilégio.
- Consultas parametrizadas, gestão de segredos e dependências atualizadas.
- Logs sem dados sensíveis, alertas e revisão periódica de permissões.
- Segmentação de rede, backups e testes de recuperação.
- Testes autorizados em laboratório, correções revisadas e retestes de regressão.

## Referências

- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
