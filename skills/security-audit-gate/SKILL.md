---
id: security-audit-gate
version: 2.0.0
kind: procedural-sop
projects: [gometa, crm, frameworks, labmoveis, jotabe.ia.br, frota]
domains: [security, compliance, backend, audit, sast]
stack: [go, python, nextjs, astro, postgres, docker, traefik]
triggers: ["auditoria de seguranca", "security audit", "security-audit-gate", "revisao de seguranca", "owasp", "sast sandbox", "vazamento de dados"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes", "tech:data-postgres-neon-redis-sqlite"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "vetor svg"]
steps_summary: "Setup Externo + Sandbox Docker -> Recon -> Hunting em Waves -> Verificador Independente -> Findings/Ledger -> Relatorio Target-Neutral"
---
# SOP: Gate de Auditoria de Segurança em Sandbox (`security-audit-gate`)

Integra a metodologia defensiva de 6 fases (`C:\Users\jotab\.agents\skills\security-audit\{SKILL.md,HUNTING.md,VALIDATION-AND-REPORTING.md}`) com isolamento estrito via Docker (`scripts/run-security-audit-sandbox.ps1`).

## Procedimento

1. **Preparar ambiente externo e sandbox OS-enforced (`scripts/run-security-audit-sandbox.ps1`)**:
   - Definir perfil conforme rigor do projeto: `quick` (`easy`), `standard` (`medium`), `deep` (`hard`).
   - Criar diretório de saída **fora** do repositório alvo: padrão `~/security-audit-skill/<repo-name>/run-<N>` (nunca gravar artefatos ou temporários dentro do repo alvo).
   - Executar comandos target-controlled exclusivamente via `scripts/run-security-audit-sandbox.ps1`, garantindo:
     - `--network=none` (zero egress; loopback isolado apenas quando estritamente necessário);
     - `--read-only` + `--cap-drop=ALL` + `--security-opt=no-new-privileges:true`;
     - limites explícitos (`--cpus=2`, `--memory=1g`, `--pids-limit=128`);
     - repositório montado `:ro` em `/target`, escrita permitida apenas em `/scratch` (`agents/<agent-id>/scratch/`);
     - ambiente limpo por allowlist (`HOME=/scratch`, `TMPDIR=/scratch/tmp`), sem herdar tokens ou variáveis do host.
   - Se qualquer controle do sandbox não puder ser aplicado, não executar código do alvo; registrar `needs_validation` com o bloqueio exato.
2. **Fase 1 — Reconnaissance (`RECONNAISSANCE.md`)**:
   - Mapear superfície de ataque (endpoints HTTP, webhooks, filas, formulários, CSP/headers, variáveis de ambiente e trust boundaries) via leitura estática somando `graft`/`rg`.
   - Registrar `run-metadata.json`, `architecture.md` e o plano determinístico de unidades em `coverage-ledger.json`.
3. **Fase 2 — Coverage-led Hunting Waves (`HUNTING.md`)**:
   - Investigar cada unidade a partir de um invariante concreto: principal de menor confiança → entrada aceita → controle esperado → caminho até o sink → impacto observável mínimo.
   - Verificar segredos/chaves hardcoded, PII exposta (CPF, telefone, logs para LLMs sem mascaramento), AuthN/AuthZ (isolamento de tenant, assinatura HMAC), SQL parametrizado (`pgx`, `asyncpg`, `sqlite3 ?`), validação Pydantic/Zod, SSRF, XSS/CSP (`onclick` inline, `innerHTML`) e hardening de container (usuário não-root, portas expostas).
4. **Fase 3 — Candidate Validation com Verificador Independente (`VALIDATION-AND-REPORTING.md`)**:
   - Consolidar candidatos por `fingerprint` estável e entregá-los a um verificador fresco que não participou da caça.
   - O verificador tenta refutar o candidato relendo a origem exata (`arquivo:linha`) e reproduzindo o efeito mínimo em sandbox com fixtures dummy; promove somente arquivos allowlisted de `scratch/` para `artifacts/` via validação sem symlinks.
5. **Fases 4 e 5 — Saída Estruturada & Verificação Final**:
   - Gravar `findings.json` separando rigorosamente `confirmed`, `needs_validation` (sem atribuir severidade) e `rejected`.
   - Calibrar severidade dos `confirmed`: `critical`, `high`, `medium`, `low`, `informational`. Validar consistência com `coverage-ledger.json`.
6. **Fase 6 — Relatório Target-Neutral e Veredito do Gate**:
   - Gerar `REPORT.md`, `FINDINGS-DETAIL.md` e `NEEDS-VALIDATION.md` sem comandos de ataque ao vivo.
   - **Veredito do Gate**:
     - `FAIL`: qualquer achado `critical` ou `high` confirmado, ou segredo/credencial exposta no código/build.
     - `WARN`: achados `medium`/`low` ou itens `needs_validation` dependentes de topologia externa documentados com plano seguro.
     - `PASS`: zero achados `critical`/`high` confirmados e cobertura planejada concluída.

## Checklist de Gate
- [ ] Execução confinada validada via `scripts/run-security-audit-sandbox.ps1` (`--network=none`, `/target` `:ro`, escrita apenas em `/scratch`).
- [ ] Saída gravada fora do repositório alvo (`~/security-audit-skill/<repo>/run-<N>`).
- [ ] Candidatos validados por verificador independente antes da emissão de severidade (`critical`/`high` = `FAIL` automático).
- [ ] Zero credenciais, tokens ou dados sensíveis reais nos artefatos, logs ou código-fonte.
