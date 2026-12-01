---
id: br-marketplaces-meli
version: 1.0.0
kind: procedural-sop
projects: [labmoveis, crm]
domains: [ecommerce, marketplace, mercado-livre, fiscal, br]
stack: []
triggers: ["mercado livre", "meli", "buy box catalogo", "reputacao mercadolider", "mercado envios full", "precificacao marketplace"]
requires_context: []
requires_tools: []
excludes_when: ["integracao pix backend", "copy landing", "post linkedin"]
steps_summary: "Margem liquida e fiscal (NF-e/ST/DIFAL) -> Anuncio e ficha -> Buy Box Catalogo -> Logistica e reputacao -> Product Ads"
---
# SOP: Operação de Vendedor no Mercado Livre Brasil (MELI)

Padroniza precificação líquida com carga tributária BR, estruturação de anúncios, disputa de Buy Box no Catálogo, logística (Full/Flex/Coleta) e proteção de reputação no Mercado Livre.

## Procedimento

1. **Calcular preço líquido e carga fiscal antes de publicar**:
   - Aplicar fórmula: `PREÇO = (CUSTO + DESPESA_FIXA + MARGEM_ALVO + FRETE_BANCADO + IMPOSTO_R$) / (1 - COMISSÃO_%)`, somando tarifa fixa quando aplicável abaixo do piso de R$.
   - Decidir entre **Clássico** (comissão menor) e **Premium** (comissão maior com parcelamento sem juros para ticket alto).
   - Mapear **NF-e obrigatória** (100% das vendas), **Substituição Tributária (ST)** por NCM/UF e **DIFAL ICMS** em vendas interestaduais a consumidor final; nunca publicar abaixo do piso de margem líquida.
2. **Estruturar anúncio elegível ao Catálogo e busca**:
   - Título <= **60 caracteres** no formato `[Produto] [Marca] [Modelo] [Atributo-chave] [Variação]`, sem "PROMOÇÃO", "FRETE GRÁTIS", emojis ou termos repetidos.
   - Preencher **100% da ficha técnica** com GTIN/EAN válido; publicar **>= 6 fotos 1200x1200 px** com fundo branco e 1ª foto limpa (sem selos/textos).
   - Agrupar variações (cor/tamanho) no mesmo anúncio; descrição sem links externos nem dados de contato (regra anti-desvio).
3. **Disputar e defender Buy Box no Catálogo**:
   - Mapear SKUs elegíveis ao Catálogo e comparar o ganhador atual em preço, reputação e modalidade de envio.
   - Combinar preço competitivo dentro da margem mínima + **Mercado Envios Full** + reputação verde; monitorar perda diária de Buy Box sem entrar em guerra de preço com margem negativa.
4. **Gerir logística e proteger os 3 indicadores do termômetro**:
   - Definir mix **Full** (alto giro e badge rápido), **Flex**, **Coleta** ou **Correios** por giro/peso/região.
   - Blindar os 3 indicadores da reputação (reclamações, cancelamentos por falta de estoque e atrasos de manuseio): sincronizar estoque em tempo real, nunca prometer prazo de manuseio inviável e responder perguntas/mediações em **< 24h** priorizando acordo rápido antes de escalar mediação.
5. **Controlar Product Ads por teto de ACOS**:
   - Definir teto de ACOS por margem da categoria antes de ativar campanha; revisar a cada 7 dias, negativar/pausar termos sem conversão e bloquear aumento de lance acima do teto.

## Checklist de Gate
- [ ] Preço validado com margem líquida positiva após comissão, tarifa fixa, frete subsidiado/bancado, Simples/ST e DIFAL.
- [ ] NF-e automática configurada para 100% dos pedidos e estoque sincronizado para evitar cancelamento.
- [ ] Título <= 60 chars limpo, >= 6 fotos 1200x1200 fundo branco, ficha técnica 100% com GTIN/EAN e zero links/contatos na descrição.
- [ ] Mix logístico (Full/Flex/Coleta) e SLA < 24h para perguntas e mediações definidos para manter termômetro verde.
- [ ] Campanhas de Product Ads configuradas com teto explícito de ACOS por categoria.
