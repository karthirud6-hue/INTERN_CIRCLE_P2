from pathlib import Path

import pytest

import tips_visualization.cli as cli


def test_main_prints_summary_and_exports_to_requested_directory(
    monkeypatch, capsys, tmp_path
):
    output_dir = tmp_path / "custom-charts"
    monkeypatch.setattr(cli, "load_tips", lambda: "tips")
    monkeypatch.setattr(
        cli,
        "summarize_tips",
        lambda tips: {
            "meals": 4,
            "median_bill": 25.0,
            "mean_tip_pct": 15.0,
            "bill_tip_correlation": 0.75,
        },
    )
    monkeypatch.setattr(
        cli, "export_figures", lambda tips, destination: {"chart": destination / "chart.png"}
    )

    result = cli.main(["--output-dir", str(output_dir)])

    assert result == 0
    assert f"Saved {output_dir / 'chart.png'}" in capsys.readouterr().out


def test_main_rejects_unknown_arguments():
    with pytest.raises(SystemExit) as error:
        cli.main(["--unknown"])

    assert error.value.code == 2
