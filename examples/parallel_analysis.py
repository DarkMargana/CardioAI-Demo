"""Адаптированный фрагмент CardioAI. Параллельное ожидание исходов ветвей."""

from time import perf_counter


def join_branches(executor, classification, morphology, run_submitted, submitted, ready, unavailable):
    # Из создания заданий и исполнителя сохранён только участок ожидания результатов.
    # Аналитические функции, подготовка входов и сборка отчёта остаются за пределами листинга.
    with executor:
        try:
            for index, job in enumerate((classification, morphology)):
                submitted[index] = executor.submit(run_submitted, index, job)
        except (RuntimeError, OSError):
            pass
        finally:
            ready.set()
        waiting = perf_counter()
        first, second = (
            submitted[index].result() if index in submitted else unavailable()
            for index in range(2)
        )
        return first, second, perf_counter() - waiting
