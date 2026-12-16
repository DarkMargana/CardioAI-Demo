"""Адаптированный фрагмент CardioAI. Возврат трассы из готового решения агента."""


def trace_for(outcome, lead):
    # Метод результата выделен в функцию. Политика выбора и критерии оценки исключены.
    if lead == outcome.lead and outcome.candidate is not None:
        return outcome.candidate
    return next((row.baseline for row in outcome.baseline.leads if row.lead == lead), None)
