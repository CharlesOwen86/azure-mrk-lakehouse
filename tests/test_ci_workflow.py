from __future__ import annotations

from pathlib import Path


def test_github_actions_lints_tests_scans_and_validates_terraform(project_root: Path) -> None:
    workflow = (project_root / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "ruff check" in workflow
    assert "pytest" in workflow
    assert "python -m lakehouse scan" in workflow
    assert "python -m lakehouse run" in workflow
    assert "terraform fmt" in workflow
    assert "terraform validate" in workflow
    assert "terraform init -backend=false" in workflow
    assert "terraform apply" not in workflow
    assert "terraform plan" not in workflow


def test_powerbi_measures_reference_gold_facts(project_root: Path) -> None:
    dax = (project_root / "powerbi" / "measures.dax").read_text(encoding="utf-8")
    assert "fact_ticket_line[line_amount]" in dax
    assert "Net Sales" in dax
    assert "dim_member[is_active]" in dax
