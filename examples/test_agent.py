"""Адаптированный фрагмент реального теста CardioAI. Повторный доступ к результату."""


def test_repeated_call_returns_same_outcome(state, run_agent, retry_tool, unexpected_tool):
    # Оставлена проверка повторного обращения. Рабочее ядро, фикстуры и сценарий
    # реентерабельности в демонстрационный репозиторий не перенесены.
    first = run_agent(state, retry_tool=retry_tool)
    assert run_agent(state, retry_tool=unexpected_tool) is first
