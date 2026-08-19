import pytest

from calculator.cli import main


def test_main_add(monkeypatch, capsys) -> None:
    inputs = iter(["add", "2", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main()

    assert capsys.readouterr().out == "5.0\n"


def test_main_rejects_unknown_operation(monkeypatch) -> None:
    monkeypatch.setattr("builtins.input", lambda _: "divide")

    with pytest.raises(SystemExit, match="Unknown operation: divide"):
        main()
