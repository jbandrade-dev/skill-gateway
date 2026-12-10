# Dossiê: Backend, dados e infra

- Pesquisa: subagente Haiku (somente leitura), 2 rodadas, 2026-12-10. Revisão: Opus coordenador.
- Ferramentas: 1ª rodada Bash/WebSearch/Context7 negados; 2ª rodada `gh api` GET funcionou. Nenhum acesso a servidor.

## Fontes

| Repo/doc | Estrelas | Último push | Licença (API) | Aproveitável | Recomendação |
|---|---|---|---|---|---|
| postgres/postgres (`doc/src/sgml/ref/pg_dump.sgml`, `pg_restore.sgml`) | — (doc oficial) | — | PostgreSQL | `pg_dump -Fc`, `pg_restore --list` (**reconferido pelo coordenador**) | fonte da `db-migracao-segura-postgres` |
| docker/cli (`docs/reference/commandline/service_rollback.md`) | — (doc oficial) | — | Apache-2.0 | `docker service rollback` (**reconferido pelo coordenador**) | referência |
| docker/docs (`content/manuals/engine/swarm/services.md`) | — | — | — | `--rollback`, `--rollback-failure-action` (padrão `pause`), `--update-failure-action` | referência |
| hibiken/asynq | 13.878 | 2026-11-11 | MIT | fila Redis do GoMeta | manter |
| pressly/goose | 11.921 | 2026-12-05 | NOASSERTION | migrations up/down | candidata |
| golang-migrate/migrate | 19.249 | 2026-11-16 | NOASSERTION | migrations | candidata |
| jackc/pgx | 14.623 | 2026-12-04 | MIT | driver | manter |
| go-chi/chi | 23.357 | 2026-12-07 | MIT | router | manter |
| fastapi/fastapi | 105.327 | 2026-12-09 | MIT | — | manter |
| astral-sh/uv | 93.163 | 2026-12-10 | Apache-2.0 | — | manter |
| sqlc-dev/sqlc | 18.649 | 2026-12-09 | MIT | SQL tipado | avaliar |
| traefik/traefik | 66.078 | 2026-12-10 | MIT | — | manter |
| portainer/portainer | 38.981 | 2026-12-10 | Zlib | — | manter |
| n8n-io/n8n | 213.684 | 2026-12-10 | NOASSERTION | — | manter |
| cloudflare/workers-sdk | 4.800 | 2026-12-10 | Apache-2.0 | wrangler | manter |
| wal-g/wal-g | 4.540 | 2026-12-07 | NOASSERTION | backup contínuo | candidata |

## Matriz tecnologia → skill

| Tecnologia | Skill | Situação |
|---|---|---|
| Migração Postgres com dump e volta | — | **criada `db-migracao-segura-postgres`** (inclui ensaio de restore) |
| Teste periódico de restore | `ops-lgpd-readiness` pede registro | coberto pelo passo 5 da nova skill (trigger "restore drill") |
| Swarm rollback | `ops-lgpd-readiness` passos 2 e 5 | coberto |
| Cloudflare Worker rollback | — | lacuna (comando `wrangler` não confirmado) |
| n8n export/versionamento de workflows | — | lacuna (doc de CLI não localizada) |
| Ferramenta de migração Go | `secondbrain/stack/go-backend.md` sem ferramenta nomeada | não confirmada nos projetos (`go.mod`/`package.json` sem goose/migrate) |

## Achado rejeitado pelo coordenador
O Haiku afirmou que `docker service rollback` (citado em `ops-lgpd-readiness`) não existe e recomendou trocar por `docker service update --rollback`. **Falso**: `docker/cli` documenta `docker service rollback` ("Revert changes to a service's configuration"). `ops-lgpd-readiness` não foi alterada.
