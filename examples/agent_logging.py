"""Адаптированный фрагмент CardioAI. Сокращённая запись события агента."""


def decision_record(event):
    # Из представления события выбраны только поля, описывающие действие и его исход.
    # Внутренние параметры, промежуточные измерения и контекст запуска исключены.
    return {
        "seq": event.seq,
        "stage": event.stage.value,
        "action": event.action.value,
        "reason": event.reason.value,
        "disposition": event.disposition.value,
    }
