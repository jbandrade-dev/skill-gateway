"""36-query PT-BR benchmark asserting >=90% Top-3 accuracy, <15ms avg latency, <1,000 tokens, and logging."""

from __future__ import annotations

from pathlib import Path

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import index_repository
from skill_gateway.search import DecisionRouter, SkillGatewayEngine

BENCHMARK_QUERIES: list[tuple[str, str | None, str | None, str | None, str]] = [
    # Copy & Marketing PT-BR (Opus)
    ("escrever copy da landing page da jotabe", "jotabe.ia.br", "marketing", None, "copy-landing-ptbr"),
    ("preciso melhorar a headline e hero section da home", "jotabe.ia.br", "copywriting", None, "copy-landing-ptbr"),
    ("limpar vicios de linguagem e revisar texto para nao soar como ia", "jotabe.ia.br", "copywriting", None, "copy-escrita-ptbr"),
    ("fazer revisao editorial em sete varreduras no rascunho", "jotabe.ia.br", "copy-editing", None, "copy-editing"),
    ("criar variacoes de anuncio meta ads com hook para whatsapp", "gometa", "paid-media", None, "copy-ad-creative"),
    ("estruturar oferta comercial com garantia e ancora de valor", "jotabe.ia.br", "offers", None, "copy-offers"),
    ("melhorar conversao cro do formulario e botao cta da pagina", "jotabe.ia.br", "cro", None, "copy-cro"),
    ("mapear voz do cliente e fontes brasil antes de escrever", "jotabe.ia.br", "research", None, "copy-customer-research"),
    ("planejar tamanho de amostra de teste ab na landing", "jotabe.ia.br", "analytics", None, "copy-ab-testing"),
    ("reunir conselho de marketing para escolher angulo de posicionamento", "jotabe.ia.br", "strategy", None, "copy-marketing-council"),
    ("atualizar product marketing e aprovacoes de texto da marca", "jotabe.ia.br", "marketing", None, "copy-product-marketing"),
    # Redes Sociais Consolidadas (Instagram, LinkedIn, YouTube)
    ("criar roteiro de instagram reel com hook e beat sheet", "gometa", "instagram", None, "social-instagram"),
    ("gerar carrossel 1080x1350 e legenda para instagram", None, "instagram", None, "social-instagram"),
    ("escrever post linkedin com hook direto e humanizar texto", "jotabe.ia.br", "linkedin", None, "social-linkedin"),
    ("planejar calendario semanal e responder comentarios no linkedin", "frota", "linkedin", None, "social-linkedin"),
    ("escrever roteiro youtube com retencao capitulos e shorts", "gometa", "youtube", None, "social-youtube"),
    # Regras BR (PIX, WhatsApp Cloud, Mercado Livre)
    ("implementar cobranca pix brcode e webhook idempotente por e2eid", None, "payments", "go", "br-pix-integration"),
    ("configurar template hsm e janela 24h na whatsapp cloud api", "crm", "messaging", None, "br-whatsapp-cloud"),
    ("calcular margem liquida frete e buy box no mercado livre", None, "ecommerce", None, "br-marketplaces-meli"),
    # Dev Tooling
    ("testar fluxo visual no browser em runtime usando reticle", "crm", "qa", "nextjs", "dev-reticle-verify"),
    ("auditar ui anti slop acessibilidade e motion no frontend", "jotabe.ia.br", "frontend", "astro", "dev-ui-anti-slop"),
    # ArtCraft Docker Suite (11 tools)
    ("criar icone e diagrama vetorial svg limpo usando vectorcraft", "jotabe.ia.br", "design", "artcraft-mcp", "artcraft-vector"),
    ("editar banner e composicao de imagem no photocraft", "gometa", "design", "artcraft-mcp", "artcraft-photo"),
    ("prototipar tela e ui ux no figcraft antes do codigo", "crm", "ui", "artcraft-mcp", "artcraft-fig"),
    ("montar apresentacao de proposta comercial em pptx no deckcraft", "crm", "sales", "artcraft-mcp", "artcraft-deck"),
    ("gerar proposta comercial e contrato em docx no wordcraft", "crm", "docs", "artcraft-mcp", "artcraft-word"),
    ("extrair texto e combinar paginas de pdf no pdfcraft", "labmoveis", "pdf", "artcraft-mcp", "artcraft-pdf"),
    ("diagramar catalogo editorial em colunas no designcraft", "labmoveis", "editorial", "artcraft-mcp", "artcraft-design"),
    ("criar animacao lottie json para home no effectcraft", "jotabe.ia.br", "motion", "artcraft-mcp", "artcraft-effect"),
    ("cortar e exportar video mp4 h264 no filmcraft", "gometa", "video", "artcraft-mcp", "artcraft-film"),
    ("tratar exposicao e cor de fotografia no lightcraft", "jotabe.ia.br", "photo", "artcraft-mcp", "artcraft-light"),
    ("converter desenho dxf dwg tecnico usando cadcraft", "labmoveis", "cad", "artcraft-mcp", "artcraft-cad"),
    # Meta-Skill de Producao & Sub-Gates + Core
    ("rodar portao completo de producao go no-go antes do deploy", "jotabe.ia.br", "release", None, "release-production-gate"),
    ("executar auditoria estatica de seguranca em sandbox sem egress", "gometa", "security", "go", "security-audit-gate"),
    ("verificar testes build reproduzivel e typecheck antes da release", "frameworks", "ci", "python", "tests-and-build-gate"),
    ("auditar seo tecnico html schema-dts json-ld e geo ai search", "jotabe.ia.br", "seo", "astro", "seo-geo-audit"),
    ("checar lighthouse core web vitals lcp inp cls e wcag axe-core", "jotabe.ia.br", "performance", "astro", "lighthouse-a11y-gate"),
    ("checar segredos backup healthcheck e lgpd antes de publicar", "crm", "ops", "docker", "ops-lgpd-readiness"),
    ("qualificar site de empresa b2b e extrair contatos com scrapling", "frameworks", "b2b", "python", "prospect-site-qualify"),
    ("testar calculo de romaneio e lista de corte de arquivo skp em sandbox", "labmoveis", "marcenaria", None, "romaneio-skp-sandbox"),
    ("vetorizar imagem complexa ou croqui usando unlimited-svg no kaggle", "labmoveis", "vector", "kaggle-gpu", "svg-vectorize-kaggle"),
]


def test_ptbr_36_plus_query_benchmark(tmp_path: Path) -> None:
    base = GatewayPaths.from_root()
    paths = GatewayPaths(
        root=base.root,
        skills_dir=base.skills_dir,
        secondbrain_dir=base.secondbrain_dir,
        db_path=tmp_path / "benchmark.db",
    )
    index_repository(paths)
    engine = SkillGatewayEngine(paths=paths)

    hits_top3 = 0
    hits_top1 = 0
    latencies: list[float] = []
    max_tokens = 0
    misses: list[tuple[str, str, list[str]]] = []

    for intent, project, domain, tech, expected in BENCHMARK_QUERIES:
        result = engine.search(intent=intent, project=project, domain=domain, tech=tech)
        candidate_ids = [c.id for c in result.candidates]
        assert len(result.candidates) <= 5
        assert result.token_estimate < 1000, f"Payload exceeded 1000 tokens for {intent!r}"
        max_tokens = max(max_tokens, result.token_estimate)
        latencies.append(result.latency_ms)

        if candidate_ids and candidate_ids[0] == expected:
            hits_top1 += 1
        if expected in candidate_ids[:3]:
            hits_top3 += 1
        else:
            misses.append((intent, expected, candidate_ids))

    total = len(BENCHMARK_QUERIES)
    accuracy_top3 = hits_top3 / total
    avg_latency_ms = sum(latencies) / len(latencies)

    print(
        f"\nBENCHMARK: total={total} top1={hits_top1}/{total} ({hits_top1/total:.1%}) "
        f"top3={hits_top3}/{total} ({accuracy_top3:.1%}) avg_ms={avg_latency_ms:.3f} max_tokens={max_tokens}"
    )
    if misses:
        print("MISSES:", misses)

    assert total >= 30
    assert accuracy_top3 >= 0.90, f"Top-3 accuracy {accuracy_top3:.2%} below 90%: {misses}"
    assert avg_latency_ms < 15.0, f"Avg latency {avg_latency_ms:.3f}ms >= 15ms"
    assert max_tokens < 1000

    logs = engine.recent_logs(limit=100)
    assert len(logs) == total
    assert all(log["router_mode"] == "off" for log in logs)
    assert all(log["selected_skill"] for log in logs)
    assert hits_top1 >= int(total * 0.75)


def test_excludes_when_filters_out_non_matching_intent(tmp_path: Path) -> None:
    base = GatewayPaths.from_root()
    paths = GatewayPaths(
        root=base.root,
        skills_dir=base.skills_dir,
        secondbrain_dir=base.secondbrain_dir,
        db_path=tmp_path / "exclude.db",
    )
    index_repository(paths)
    engine = SkillGatewayEngine(paths=paths)

    result = engine.search(intent="escrever cold email B2B com headline curta", domain="copywriting")
    ids = [c.id for c in result.candidates]
    assert "copy-landing-ptbr" not in ids


def test_decision_router_modes(tmp_path: Path) -> None:
    base = GatewayPaths.from_root()
    paths = GatewayPaths(
        root=base.root,
        skills_dir=base.skills_dir,
        secondbrain_dir=base.secondbrain_dir,
        db_path=tmp_path / "router.db",
    )
    index_repository(paths)

    for mode in ("off", "shadow", "active"):
        engine = SkillGatewayEngine(paths=paths, router=DecisionRouter(mode=mode))
        res = engine.search(intent="copy da landing page", project="jotabe.ia.br")
        assert res.router_mode == mode
        assert res.selected_skill == "copy-landing-ptbr"
        assert 0.0 < res.confidence <= 1.0
