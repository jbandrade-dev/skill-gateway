---
id: br-pix-integration
version: 1.0.0
kind: procedural-sop
projects: [gometa, crm, jotabe.ia.br]
domains: [payments, pix, backend, compliance, br]
stack: [go, python, nodejs, postgres]
triggers: ["integracao pix", "webhook pix", "br code", "conciliacao pix", "devolucao pix", "med bcb", "cobrança pix"]
requires_context: ["tech:data-postgres-neon-redis-sqlite"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "ui frontend"]
steps_summary: "PSP e auth mTLS/OAuth2 -> Cobranca cob/cobv + BR Code -> Webhook idempotente e2eid -> Polling fallback + D+1 -> Devolucao e MED -> Gate"
---
# SOP: Integração PIX (API BCB, Webhooks, Conciliação e MED)

Padroniza integrações PIX ponta a ponta no ecossistema brasileiro (Banco Inter, Efí, Itaú, Sicredi, Asaas, Stark Bank): geração de cobrança, BR Code EMV, webhook idempotente, conciliação ativa e devoluções/MED.

## Procedimento

1. **Definir modalidade, PSP e autenticação segura**:
   - Escolher entre **Cobrança Imediata** (`POST /v2/cob`, expira conforme `calendario.expiracao`) e **Cobrança com Vencimento** (`POST /v2/cobv`, suporta juros/multa).
   - Validar `txid` estritamente no padrão BCB (**26 a 35 caracteres alfanuméricos** na cobrança imediata; formatos inválidos causam rejeição silenciosa).
   - Configurar **mTLS + OAuth2 (`client_credentials`)** com refresh automático de token; armazenar certificado e chave privada exclusivamente em cofre (Vault / Secrets Manager / Docker Secrets), nunca no repositório.
2. **Gerar BR Code (EMV QR Code) e tratar chaves DICT**:
   - Suportar os tipos de chave (CPF/CNPJ, e-mail, telefone E.164, EVP aleatória) e consultar DICT quando necessário.
   - Emitir payload EMV dinâmico com **CRC16 validado** e string "copia e cola" correspondente.
3. **Implementar webhook idempotente e rápido**:
   - Validar autenticidade da chamada (mTLS / assinatura do PSP).
   - Responder **HTTP 2xx em < 2 segundos** antes de executar lógica pesada (resposta lenta provoca reenvios em cascata do PSP).
   - Tratar todo webhook como potencialmente duplicado: usar **`e2eid` (`endToEndId`) como chave única de deduplicação** em banco antes de baixar qualquer pedido/fatura.
4. **Implementar conciliação ativa e divergências**:
   - Nunca depender apenas de webhook: agendar **polling de fallback** (`GET /v2/pix`) para capturar liquidações cujo webhook falhou.
   - Conciliar valor recebido vs esperado tratando pagamento **parcial, a maior ou duplicado**.
   - Executar job de **reconciliação D+1** cruzando liquidações locais contra o extrato do PSP.
5. **Configurar PIX Devolução, MED e LGPD**:
   - Implementar `PUT /v2/pix/{e2eid}/devolucao/{id}` validando que a soma devolvida nunca excede o valor originalmente recebido no `e2eid`.
   - Documentar janela regulatória e fluxo de abertura do **MED (Mecanismo Especial de Devolução)** para atendimento/financeiro.
   - Mascarar CPF/CNPJ em logs (LGPD), nunca logar chave privada/certificado nem expor EVP sensível em logs públicos.

## Checklist de Gate
- [ ] Certificado mTLS e chave privada em cofre seguro (fora do Git) e OAuth2 `client_credentials` com refresh automático.
- [ ] `txid` validado entre 26 e 35 caracteres alfanuméricos e CRC16 do BR Code verificado contra o payload EMV.
- [ ] Webhook responde `2xx` em `< 2s`, valida mTLS/assinatura e deduplica por `e2eid` único no banco (reenvio simulado em sandbox sem baixa dupla).
- [ ] Polling fallback (`GET /v2/pix`), tratamento de valor divergente (parcial/a maior) e conciliação D+1 implementados.
- [ ] Fluxo de devolução testado em sandbox dentro do limite recebido e CPF/CNPJ mascarados nos logs.
