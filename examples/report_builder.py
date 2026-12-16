"""Адаптированный фрагмент CardioAI. Объединение структурированных исходов."""


def combine_branches(classification, morphology):
    # Показаны технический статус и поля ветвей. Путь входного файла и заключение исключены.
    cls_ok = classification.get("status") == "completed"
    morph_ok = morphology.get("status") == "completed"
    st_ok = morphology.get("st_classification", {}).get("status", "completed") == "completed"
    status = "completed" if cls_ok and morph_ok and st_ok else (
        "partial" if cls_ok or morph_ok else "failed"
    )
    return {
        "status": status,
        "classification": classification,
        "morphology_branch": morphology,
    }
