---
id: br-whatsapp-cloud
version: 1.0.0
kind: procedural-sop
projects: [crm, jotabe.ia.br, gometa, labmoveis]
domains: [whatsapp, messaging, compliance, lgpd, br]
stack: [nodejs, python, n8n]
triggers: ["whatsapp cloud api", "template hsm", "janela 24h", "opt-in whatsapp", "qualidade numero waba", "whatsapp business api"]
requires_context: ["tech:infra-swarm-traefik-n8n-hermes"]
requires_tools: []
excludes_when: ["copy landing", "post linkedin", "pix backend puro"]
steps_summary: "WABA e Cloud API vs BSP -> Categorizacao HSM -> Janela 24h e audio -> Opt-in/Opt-out LGPD -> Warm-up e monitor qualidade"
---
# SOP: Operação WhatsApp Business Platform (Cloud API, HSM, Janela 24h e LGPD)

Padroniza arquitetura e operação de WhatsApp Business Platform (Cloud API direta ou BSP) no Brasil: templates HSM, janela de sessão de 24h, registro de opt-in LGPD, warm-up e proteção de qualidade do número.

## Procedimento

1. **Provisionar WABA e definir canal**:
   - Avaliar Cloud API direta via Meta vs BSP brasileiro conforme volume, markup e integrações.
   - Verificar WABA, aprovar `display name` conforme políticas da Meta e assinar webhook de status (`sent`, `delivered`, `read`, `failed`).
2. **Categorizar e submeter templates HSM corretamente**:
   - Classificar pela intenção real (a Meta recategoriza e cobra diferença se marcar errado):
     - `UTILITY`: confirmação de pedido, atualização de entrega, cobrança PIX de pedido existente.
     - `MARKETING`: ofertas, promoções, reengajamento, carrinho abandonado.
     - `AUTHENTICATION`: OTP / código de login.
   - Configurar idioma `pt_BR`, variáveis de exemplo realistas e botões (`QUICK_REPLY` / `URL`) claros.
3. **Respeitar janela de 24h e suporte a áudio/mídia**:
   - Mensagens livres de sessão só são permitidas e gratuitas dentro da **janela de 24h** após interação do cliente (priorizar primeira resposta rápida para manter sessão ativa; fora da janela, enviar apenas template aprovado).
   - Tratar **áudios recebidos** (transcrição) e mídia no fluxo de atendimento/bot, pois áudio é padrão recorrente de uso no Brasil.
4. **Aplicar opt-in verificável e opt-out obrigatório (LGPD + Anti-spam)**:
   - Proibido disparar para listas compradas ou raspadas. Registrar cada opt-in com `phone_e164`, `categoria_consentida`, `origem` (checkout, QR, clique-para-WhatsApp), `base_legal_lgpd`, `texto_consentimento`, `timestamp` e `ip`.
   - Toda comunicação proativa/marketing deve oferecer saída simples (ex.: "Responda SAIR para não receber mais") com descadastro automático (`opt_out_em`).
5. **Executar warm-up e monitorar saúde do número**:
   - Aquecer números novos gradualmente pelos tiers de mensageria (`1k -> 10k -> 100k -> ilimitado`).
   - Monitorar qualidade (`Green / Yellow / Red`) no Meta Business Suite e manter taxa de denúncia/bloqueio **< 0,5% em 24h**. Se cair para `Yellow`, pausar envios de `MARKETING` e manter apenas `UTILITY` até estabilizar.

## Checklist de Gate
- [ ] WABA verificado, `display name` aprovado e webhook de status (`sent/delivered/read/failed`) ativo.
- [ ] Templates HSM classificados pela intenção real (`UTILITY` / `MARKETING` / `AUTHENTICATION`) com exemplos válidos em `pt_BR`.
- [ ] Regra da janela de 24h aplicada no roteamento (fora da janela apenas templates aprovados) e tratamento de áudio previsto.
- [ ] Opt-in registrado com origem/timestamp/base legal LGPD e palavra-chave de opt-out (`SAIR`) automatizada.
- [ ] Warm-up respeitando tier atual e alerta configurado para qualidade != `Green` ou bloqueios >= `0,5%`.
