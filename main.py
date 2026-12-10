from performance_analyzer import (
    validate_score,
    compute_grade,
    analyze_class
)

data = [
    ('Asha', 92.5),
    ('Rohan', 38.0),
    ('Invalid', -15.0),
    ('Absent', 'absent')
]

processed = []

for name, score in data:

    valid, value = validate_score(score)

    if valid:
        grade, gpa = compute_grade(value)

        processed.append({
            'name': name,
            'score': value,
            'valid': True
        })

        print(name, "Grade:", grade, "GPA:", gpa)

    else:
        processed.append({
            'name': name,
            'score': 0.0,
            'valid': False
        })

        print(name, "Invalid Score Rejected")

avg, pass_pct = analyze_class(processed)

print("\nCLASS ANALYTICS")
print("Average:", avg)
print("Pass Percentage:", pass_pct, "%")