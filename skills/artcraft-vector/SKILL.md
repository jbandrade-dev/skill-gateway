---
id: artcraft-vector
version: 1.0.0
kind: tool-playbook
projects: [jotabe.ia.br, crm, frota]
domains: [design, vector, svg, graphics]
stack: [astro, nextjs, tailwind, rust]
triggers: ["vetor svg", "artcraft", "criar icone", "logo vetorial", "diagrama svg", "ilustracao vetorial"]
requires_context: ["tool:artcraft-mcp"]
requires_tools: ["artcraft-mcp"]
excludes_when: ["auditoria de seguranca", "deploy producao", "qualificacao b2b"]
steps_summary: "Spec geometrica -> ArtCraft MCP -> ViewBox/Paths -> Contraste -> Exportar derivados -> Gate"
---
# Playbook: Criação Vetorial com ArtCraft MCP

## Procedimento
1. **Especificar dimensões e paleta**: Definir `viewBox` exato (ex.: `0 0 24 24` para ícone ou `0 0 1200 630` para diagrama), tokens de cor e fundo (claro/escuro/transparente) antes de chamar ferramentas.
2. **Construir primitivas via ArtCraft MCP**: Montar camadas nomeadas, formas geométricas alinhadas em grid inteiro e evitar filtros pesados que quebrem renderização em navegadores.
3. **Normalizar paths e tipografia**: Converter textos críticos para paths quando houver risco de fonte ausente, remover grupos vazios e atributos redundantes.
4. **Verificar contraste e legibilidade**: Checar contraste WCAG (>= 4.5:1 para texto/ícones funcionais) e testar em tamanho reduzido (16px/24px ou mobile 360px).
5. **Exportar e integrar no projeto**: Salvar SVG otimizado (e PNG derivado se necessário para OpenGraph) na pasta de assets do projeto e confirmar carregamento via runtime.

## Checklist de Gate
- [ ] `viewBox` explícito sem dimensões hardcoded quebrando responsividade.
- [ ] Zero caminhos abertos acidentais ou fontes locais não embarcadas.
- [ ] Asset renderizado e conferido visualmente no destino final.
