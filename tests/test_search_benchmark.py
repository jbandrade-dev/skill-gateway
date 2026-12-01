"""20-query PT-BR benchmark asserting >=90% Top-3 accuracy, <15ms avg latency, <1,000 tokens, and logging."""

from __future__ import annotations

from pathlib import Path

from skill_gateway.config import GatewayPaths
from skill_gateway.indexer import index_repository
from skill_gateway.search import DecisionRouter, SkillGatewayEngine

BENCHMARK_QUERIES: list[tuple[str, str | None, str | None, str | None, str]] = [
    ("escrever copy da landing page da jotabe", "jotabe.ia.br", "marketing", None, "copy-landing-ptbr"),
    ("preciso melhorar a headline e hero section da home", "jotabe.ia.br", "copywriting", None, "copy-landing-ptbr"),
    ("texto do site para captar donos de clinica no whatsapp", "jotabe.ia.br", None, "astro", "copy-landing-ptbr"),
    ("criar roteiro de instagram reel sobre automacao de atendimento", "jotabe.ia.br", "instagram", None, "social-instagram-reel"),
    ("gancho de 3 segundos e script video curto para reels", None, "video", "voicestudio", "social-instagram-reel"),
    ("roteiro de video curto mostrando agente no whatsapp", "jotabe.ia.br", "social", None, "social-instagram-reel"),
    ("escrever post linkedin sobre entender rotina antes de automatizar", "jotabe.ia.br", "linkedin", None, "social-linkedin-post"),
    ("quero publicar um texto linkedin com hook direto sem cara de ia", None, "linkedin", None, "social-linkedin-post"),
    ("gerar carrossel linkedin com 3 opcoes de abertura", "frota", "social", None, "social-linkedin-post"),
    ("rodar auditoria de seguranca e checar vazamento de pii no backend", "gometa", "security", "go", "security-audit-gate"),
    ("revisao de seguranca owasp antes de liberar endpoint", "crm", "security", "nextjs", "security-audit-gate"),
    ("verificar sql injection e protecao de dados pessoais nos logs", "frameworks", None, "python", "security-audit-gate"),
    ("criar icone e diagrama vetorial svg limpo usando artcraft", "jotabe.ia.br", "design", "rust", "artcraft-vector"),
    ("desenhar logo vetorial e conferir viewbox para exportacao", None, "svg", "artcraft-mcp", "artcraft-vector"),
    ("qualificar site de empresa b2b e extrair contatos com scrapling", "frameworks", "b2b", "python", "prospect-site-qualify"),
    ("raspar site para captacao de leads e validar schema pydantic", "frameworks", "prospect", "playwright", "prospect-site-qualify"),
    ("testar calculo de romaneio e lista de corte de arquivo skp em sandbox", "labmoveis", "marcenaria", None, "romaneio-skp-sandbox"),
    ("validar planilha de moveis planejados no motor decimal e webhook n8n", "labmoveis", None, "astro", "romaneio-skp-sandbox"),
    ("subir deploy em producao no docker swarm e traefik com healthcheck", "gometa", "devops", "docker", "release-production-gate"),
    ("preparar release producao com migrations e plano de rollback", "crm", "release", None, "release-production-gate"),
]


def test_ptbr_20_query_benchmark(tmp_path: Path) -> None:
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

    accuracy_top3 = hits_top3 / len(BENCHMARK_QUERIES)
    avg_latency_ms = sum(latencies) / len(latencies)

    assert accuracy_top3 >= 0.90, f"Top-3 accuracy {accuracy_top3:.2%} below 90%"
    assert avg_latency_ms < 15.0, f"Avg latency {avg_latency_ms:.3f}ms >= 15ms"
    assert max_tokens < 1000

    logs = engine.recent_logs(limit=50)
    assert len(logs) == 20
    assert all(log["router_mode"] == "off" for log in logs)
    assert all(log["selected_skill"] for log in logs)
    assert hits_top1 >= 16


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
