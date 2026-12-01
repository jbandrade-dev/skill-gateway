#!/usr/bin/env node
// Aponta padrões suspeitos de texto gerado ou traduzido em PT-BR (ver references/vicios-ptbr.md).
// Mede padrões, não qualidade: cada achado é um suspeito para decidir à mão.
// Uso: node vicios.mjs arquivo.md [outro.md ...] [--json]   (sem arquivo, lê da entrada padrão)
// Sem dependências; não acessa rede nem grava nada.
import { readFileSync } from 'node:fs';

const W = '[\\p{L}\\p{N}]';
// \b do JavaScript só conhece letras ASCII ("é" não conta como letra); esta fronteira conhece acentos.
const B = '(?:(?<=[\\p{L}\\p{N}])(?![\\p{L}\\p{N}])|(?<![\\p{L}\\p{N}])(?=[\\p{L}\\p{N}]))';
const rx = (s) => new RegExp(s.replaceAll('\\b', B), 'giu');

const rules = [
  ['contraste', 'Contraste encenado', rx(`\\bn[ãa]o (?:[ée]|se trata|era|foi)\\b[^.!?\\n]{0,80}[,.;:—–-]\\s*(?:[ée]|mas|e sim)\\b|\\bmais do que\\b|\\bn[ãa]o apenas\\b|\\bn[ãa]o s[óo]\\b[^.!?\\n]{0,60}\\bmas\\b|\\bmenos ${W}+,? mais\\b`)],
  ['ausencias', 'Lista de ausências', rx(`\\bsem ${W}+(?: ${W}+)?[,.]\\s*sem ${W}+`)],
  ['arremate', 'Arremate de gerúndio', rx(`,\\s*(?:garantindo|proporcionando|permitindo|otimizando|oferecendo|trazendo|gerando|assegurando|possibilitando|potencializando|aumentando|reduzindo|deixando)\\b`)],
  ['pergunta-resposta', 'Pergunta que responde a si mesma', rx(`(?:^|[.!]\\s+)(?:o resultado|e o melhor|o segredo|a resposta|o motivo|por qu[eê]|como)\\?`)],
  ['revelacao', 'Dois-pontos de revelação', rx(`\\b(?:o segredo|a verdade|o melhor|a diferença|o resultado|a chave|o detalhe)\\s*:`)],
  ['abertura', 'Abertura genérica', rx(`\\bno mundo (?:cada vez mais|atual|de hoje)|\\bnos dias (?:de hoje|atuais)|\\bcada vez mais\\b|\\bseja voc[eê]\\b|\\bimagine\\b|\\bquando o assunto [ée]\\b|\\bj[áa] parou para pensar\\b|\\bem um cen[áa]rio\\b|\\ba verdade [ée] que\\b|\\bvamos combinar\\b`)],
  ['autonarracao', 'Autonarração', rx(`\\b(?:vale ressaltar|[ée] importante (?:destacar|ressaltar|lembrar)|fica a dica|pulo do gato|isso muda tudo|confira (?:a seguir|abaixo)|neste (?:post|artigo|texto),? vamos|mas aten[çc][ãa]o)\\b`)],
  ['corporativo', 'Vocabulário corporativo', rx(`\\b(?:solu[çc](?:[ãa]o|[õo]es)|potencializ${W}*|alavanc${W}*|impulsion${W}*|revolucion${W}*|transform${W}*|inovador${W}*|inova[çc][ãa]o|disruptiv${W}*|ecossistema${W}*|jornada${W}*|robust${W}*|escal[áa]ve${W}*|de ponta|sinergi${W}*|excel[êe]ncia|descomplic${W}*|dor de cabe[çc]a|pr[óo]ximo n[íi]vel|desbloque${W}*|destrav${W}*|empoder${W}*|insights?|otimiz${W}*|eleve|elevar|sob medida|personalizad${W}*|inteligentes?|eficien${W}*|tudo em um s[óo] lugar|feito para voc[eê])\\b`)],
  ['intensificador', 'Intensificador vazio', rx(`\\b(?:realmente|verdadeiramente|extremamente|incrivelmente|simplesmente|totalmente|com toda seguran[çc]a|de verdade)\\b`)],
  ['traducao', 'Marca de tradução', rx(`\\batrav[ée]s d[aeo]s?\\b|\\bbaseado em\\b|\\bendere[çc]${W}*|\\bperform${W}*|\\bentregar valor\\b|\\bmudar o jogo\\b|\\bno final do dia\\b|\\bde forma ${W}+(?:,| e)|\\bde maneira ${W}+|\\bestar(?:emos|ei|á)? (?:enviando|realizando|entrando)\\b`)],
  ['superlativo', 'Superlativo ou prova vaga', rx(`\\bo(?:s)? melhor(?:es)?\\b|\\ba(?:s)? melhor(?:es)?\\b|\\bl[íi]der(?:es)?\\b|\\breferência\\b|\\bgarantid${W}*|\\bcomprovad${W}*|\\bmilhares de\\b|\\bespecialistas (?:recomendam|afirmam)|\\bpesquisas mostram\\b`)],
  ['fecho', 'Fecho de efeito', rx(`\\b(?:porque (?:o seu|seu|voc[eê]) (?:tempo|neg[óo]cio) (?:vale|merece)|afinal,|o futuro (?:[ée] agora|come[çc]a)|tempo [ée] dinheiro)`)],
  ['giria', 'Gíria forçada', rx(`\\b(?:bora|partiu|top|mimimi|show de bola|sextou|tamo junto)\\b`)],
  ['travessao', 'Travessão', /[—–]/g],
  ['exclamacao', 'Exclamação', /!/g],
  ['reticencias', 'Reticências', /\.\.\.|…/g],
  ['aspas-retas', 'Aspas retas', /"[^"\n]{2,}"/g],
];

const wordsOf = (s) => (s.match(/[\p{L}\p{N}]+/gu) || []).length;
const sentencesOf = (t) => t.replace(/\n+/g, ' \n ').split(/(?<=[.!?])\s+|\n/).map((s) => s.trim()).filter((s) => wordsOf(s) > 0);
const possessives = (s) => (s.match(rx('\\b(?:seu|sua|seus|suas)\\b')) || []).length;
const triad = rx('\\b[\\p{L}]+(?: [\\p{L}]+)?, [\\p{L}]+(?: [\\p{L}]+)?,? e [\\p{L}]+\\b');
const titleCase = (line) => {
  const w = line.replace(/^[#>*\-\s\d.]+/, '').split(/\s+/).filter((x) => x.length > 3);
  return w.length >= 3 && w.every((x) => /^[\p{Lu}]/u.test(x)) && line.length < 90;
};

function analyze(text, name) {
  const hits = [];
  const lines = text.split(/\r?\n/);
  lines.forEach((line, i) => {
    for (const [id, label, re] of rules) {
      for (const m of line.matchAll(re)) hits.push({ id, label, line: i + 1, match: m[0].trim() });
    }
    if (titleCase(line)) hits.push({ id: 'title-case', label: 'Title Case', line: i + 1, match: line.trim() });
    for (const m of line.matchAll(triad)) hits.push({ id: 'triade', label: 'Tríade (confira se é real)', line: i + 1, match: m[0] });
  });
  const sents = sentencesOf(text);
  const long = sents.filter((s) => wordsOf(s) > 25);
  const poss = sents.filter((s) => possessives(s) >= 3);
  for (const s of long) hits.push({ id: 'frase-longa', label: 'Frase com mais de 25 palavras', line: 0, match: s.slice(0, 90) + (s.length > 90 ? '…' : '') });
  for (const s of poss) hits.push({ id: 'possessivos', label: '3+ possessivos na frase', line: 0, match: s.slice(0, 90) + (s.length > 90 ? '…' : '') });
  const words = wordsOf(text);
  const lens = sents.map(wordsOf);
  const mean = lens.reduce((a, b) => a + b, 0) / (lens.length || 1);
  const sd = Math.sqrt(lens.reduce((a, b) => a + (b - mean) ** 2, 0) / (lens.length || 1));
  const byId = {};
  for (const h of hits) byId[h.id] = (byId[h.id] || 0) + 1;
  return {
    arquivo: name,
    palavras: words,
    frases: sents.length,
    media_palavras_frase: +mean.toFixed(1),
    variacao_tamanho: +(sd / (mean || 1)).toFixed(2),
    alertas: hits.length,
    alertas_por_100_palavras: +((hits.length * 100) / (words || 1)).toFixed(1),
    por_tipo: byId,
    achados: hits,
  };
}

const args = process.argv.slice(2);
const json = args.includes('--json');
const files = args.filter((a) => a !== '--json');
const inputs = files.length ? files.map((f) => [f, readFileSync(f, 'utf8')]) : [['(entrada)', readFileSync(0, 'utf8')]];
const results = inputs.map(([n, t]) => analyze(t, n));

if (json) {
  console.log(JSON.stringify(results, null, 2));
} else {
  for (const r of results) {
    console.log(`\n${r.arquivo}: ${r.palavras} palavras, ${r.frases} frases, média ${r.media_palavras_frase} palavras/frase, variação ${r.variacao_tamanho}`);
    console.log(`${r.alertas} alertas (${r.alertas_por_100_palavras} por 100 palavras)`);
    for (const h of r.achados) console.log(`  ${h.line ? `L${h.line}` : '   '}  [${h.label}] ${h.match}`);
  }
  console.log('\nSuspeitos, não veredito: decida cada caso pelo critério da escrita-ptbr.');
}
