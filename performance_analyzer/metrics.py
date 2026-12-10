def analyze_class(records):

    valid_scores = [
        r['score'] for r in records if r['valid']
    ]

    if not valid_scores:
        return 0.0, 0.0

    avg = sum(valid_scores) / len(valid_scores)

    passed = sum(
        1 for s in valid_scores if s >= 40
    )

    pass_pct = (passed / len(valid_scores)) * 100

    return round(avg, 2), round(pass_pct, 2)