def validate_score(score):
    try:
        val = float(score)

        if 0 <= val <= 100:
            return True, val

        return False, 0.0

    except (ValueError, TypeError):
        return False, 0.0


def compute_grade(score):
    if score >= 90:
        return 'O', 10
    elif score >= 80:
        return 'A+', 9
    elif score >= 70:
        return 'A', 8
    elif score >= 60:
        return 'B+', 7
    elif score >= 50:
        return 'B', 6
    elif score >= 40:
        return 'C', 5
    else:
        return 'F', 0