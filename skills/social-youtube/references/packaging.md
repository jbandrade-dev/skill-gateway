# Packaging YouTube: Título + Thumbnail como Unidade Única

## Regras do Linter (`scripts/title.py`)
```bash
python scripts/title.py --title "..." --thumb "3 PALAVRAS"
python scripts/title.py titles.txt
```
- **Truncamento:** **60 caracteres** na busca desktop; **40 caracteres** no feed mobile (o sujeito principal deve aparecer antes dos 40 chars).
- **Não duplicar título na thumbnail:** palavras diferentes, mesma promessa.
- **Teto de texto na thumbnail:** máximo **3 palavras** (4+ vira borrão em miniatura).
- **Especificidade:** 1 número, nome próprio ou data vence qualquer adjetivo.
- **Teto de CAIXA ALTA:** máximo **2 palavras** em maiúsculas no título antes de soar como spam.

## Fluxo de Trabalho
1. Gerar **10 títulos**, ranquear todos no `scripts/title.py` e apresentar os 3 melhores com notas e falhas apontadas.
2. Para o vencedor, entregar o brief da thumbnail: expressão, enquadramento, as 3 palavras máximas e contraste de fundo em tamanho de feed.
