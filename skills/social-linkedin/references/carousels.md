# Carrosséis em Documento PDF (LinkedIn)

## Quando Usar vs Post de Texto
- **Carrossel (Documento PDF):** quando a ideia tem **sequência** (passos, contagem regressiva, antes/depois, framework em partes).
- **Post de texto:** quando é 1 única tese/história. Dividir 1 ideia fraca em 8 slides derruba a retenção.

## Estrutura Padrão (8 a 12 slides)
Abaixo de 8 slides vira post de texto; acima de 12 a taxa de conclusão despenca.
1. **Slide 1 (COVER):** 80% do resultado. Máximo **6 palavras** grandes + 1 linha de promessa.
2. **Slide 2 (THE STAKE):** 1 frase direta dizendo por que isso importa.
3. **Slides 3 a N:** 1 ideia por slide. Título de **3 a 7 palavras** + máximo **25 palavras** de corpo (se pedir parágrafo, dividir em 2 slides).
4. **Slide N+1 (RECAP):** resumo em lista autossuficiente (slide de print/salvamento).
5. **Último slide (CTA):** 1 ação (seguir, comentar palavra-chave ou link).

## Especificações de PDF e Texto de Apoio
- Formato **1080x1350 (4:5)** para ocupar altura máxima no feed mobile; `< 100 MB`, `< 300` páginas.
- Numerar todo slide (`3/10`), `@handle` discreto no rodapé, fonte >= 28px e 1 única cor de destaque.
- Montar HTML com `<section>` por slide (`width:1080px; height:1350px; page-break-after:always`) e imprimir PDF apenas após aprovação do texto.
- Acompanhar com **2 a 3 linhas de texto no post** acima do PDF (é o gancho real no feed).
