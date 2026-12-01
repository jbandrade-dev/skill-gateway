# Carrosséis de Instagram (1080x1350)

## Quando Usar vs Reel
- **Carrossel:** ideia tem **sequência** que pede releitura (passo a passo, framework em partes, antes/depois, lista para print/salvamento).
- **Reel:** ideia depende de movimento, demonstração ao vivo ou payoff único. Se for apenas 1 afirmação, não esticar em 8 slides.

## Estrutura Padrão (6 a 10 slides; teto 20)
1. **Slide 1 (COVER):** 80% do resultado. Máximo **6 palavras** legíveis em miniatura + 1 linha de promessa abaixo.
2. **Slide 2 (THE STAKE):** 1 frase direta de por que importa. Funciona como segunda capa (Instagram reexibe carrossel começando do slide 2).
3. **Slides 3 a N:** 1 ideia por slide. Título de **3 a 7 palavras**, máximo **25 palavras** de corpo (precisou de parágrafo = dividir em 2 slides).
4. **Slide N+1 (RECAP):** resumo completo em lista autossuficiente (slide de print e envio por DM).
5. **Último slide (CTA):** 1 única ação (salvar, comentar palavra-chave ou seguir).

## Regras Visuais e de Exportação
- Dimensão **1080x1350 (4:5)** em PNG/JPEG.
- **Zona segura do grid:** manter texto da capa afastado **120px de todas as bordas** para sobreviver ao recorte do perfil.
- Numerar slides (`3/8`), incluir `@handle` discreto no rodapé de todos os slides, fonte >= 32px, 1 única cor de destaque e **alt text** obrigatório na capa.
- Legenda do carrossel segue **Job B** (gancho forte nos primeiros 125 caracteres).
- Renderização local: 1 `<section>` por slide (`width:1080px; height:1350px; page-break-after:always`) e exportar via headless Chrome ou HTML-to-image somente após aprovação do texto.
