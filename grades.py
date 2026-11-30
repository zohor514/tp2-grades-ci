def clean_grades(values):
    """Conserver uniquement les valeurs numériques entre 0 et 20."""
    cleaned = []
    for v in values:
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            if 0 <= v <= 20:
                cleaned.append(v)
    return cleaned


def average(values):
    """Calculer la moyenne ; retourner None si liste vide."""
    if not values:
        return None
    return sum(values) / len(values)


def mention(avg):
    """None -> 'Aucune note' ; < 10 -> 'Insuffisant' ; < 14 -> 'Moyen' ; >= 14 -> 'Bien'."""
    if avg is None:
        return "Aucune note"
    if avg < 10:
        return "Insuffisant"
    if avg < 14:
        return "Moyen"
    return "Très bien"

def max_grade(values):
    """Retourne la plus grande note ou None."""
    if not values:
        return None
    return max(values)