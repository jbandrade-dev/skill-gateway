---
id: db-migracao-segura-postgres
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, labmoveis, frameworks]
domains: [database, migration, backup, ops, rollback]
stack: [postgresql, neon, pg_dump, pg_restore, docker-swarm]
triggers: ["migracao de banco", "alterar schema em producao", "migrate prod", "dump antes de migrar", "testar restore do backup", "restore drill postgres"]
requires_context: ["tech:data-postgres-neon-redis-sqlite"]
requires_tools: []
excludes_when: ["sqlite local de indice", "banco descartavel de teste", "redis ou fila sem schema"]
steps_summary: "Config em uso -> Anotar versao anterior -> pg_dump -Fc -> pg_restore --list -> Restore em banco descartavel -> Migrar -> Verificar -> Registro de volta"
---
# SOP: Migração Postgres com Dump Verificado e Caminho de Volta

Toda migração de schema/dados em banco Postgres que não seja descartável. Migração sem dump verificado antes é **irreversível** e exige frase escrita do dono.

## Procedimento

1. **Partir da config em uso**: Ler a string de conexão e a versão da aplicação no servidor/painel em uso (stack do Portainer, variáveis do Neon), não da cópia local. Não exibir senha: usar a variável de ambiente (`"$DATABASE_URL"`) nos comandos.
2. **Anotar o ponto de volta**: Registrar no `HANDOFF.md` a imagem/tag da aplicação em produção, o nome do banco e a última migração aplicada (ex.: tabela de versão da ferramenta de migração do projeto).
3. **Gerar dump em formato custom**: `pg_dump -Fc -f backup-<AAAAMMDD-HHMM>.dump "$DATABASE_URL"`. Guardar fora do container da aplicação e fora do repositório.
4. **Verificar o dump**: `pg_restore --list backup-<...>.dump > /dev/null` precisa sair com código 0; o arquivo precisa ter tamanho > 0.
5. **Ensaiar o restore**: Restaurar em banco descartável (container `postgres` temporário ou branch Neon) com `pg_restore -d "$DATABASE_URL_TESTE" backup-<...>.dump` e comparar a contagem de linhas de 3 tabelas-chave com a origem. Aplicar ali a migração nova antes de produção.
6. **Migrar produção**: Rodar a ferramenta de migração do projeto (a mesma usada no ensaio), uma migração por vez quando houver dados. No `gometa` as migrações (`internal/storage/migrations/`) são aplicadas pela API na partida: ali "migrar" é publicar a imagem nova da API, então os passos 3–5 acontecem **antes do deploy** e o ensaio do passo 5 é subir a imagem nova contra o banco restaurado. Migração destrutiva (`DROP`, `ALTER ... TYPE` com perda, `DELETE` em massa) só com frase escrita do dono.
7. **Verificar**: Healthcheck da aplicação verde, consulta de sanidade nas tabelas alteradas e log sem erro de schema nos primeiros minutos.
8. **Registrar a volta**: Anotar no `HANDOFF.md` o comando exato de retorno (down migration ensaiada no passo 5 ou `pg_restore --clean -d ...` do dump) e o caminho do dump.

## Checklist de Gate
- [ ] Dump existe, tamanho > 0, e `pg_restore --list` saiu com código 0.
- [ ] Restore ensaiado em banco descartável com contagens conferidas.
- [ ] Migração rodou primeiro no banco descartável sem erro.
- [ ] Ponto de volta (tag anterior, dump, comando de retorno) registrado no `HANDOFF.md`.
- [ ] Nenhuma operação destrutiva sem frase escrita do dono; nenhuma senha exibida no chat ou em log.

## Fontes
- PostgreSQL docs (`postgres/postgres`, `doc/src/sgml/ref/pg_dump.sgml`: exemplo `pg_dump -Fc mydb > db.dump`; `pg_restore.sgml`: `--list` "List the table of contents of the archive") — verificado em 2026-12-10.
- Regras de reversibilidade e dump antes de migrar: `CLAUDE.md` global do dono, seção 6.
- Migração na partida da API: `gometa/README.md` (lido em 2026-12-10).
- Ferramentas de migração candidatas (não escolhidas aqui — usar a que o projeto já tem): `pressly/goose` (11.921 estrelas, licença NOASSERTION na API), `golang-migrate/migrate` (19.249 estrelas, NOASSERTION). Ver `docs-development/dossies/backend-dados-infra.md`.
