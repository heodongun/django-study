from decimal import Decimal


def calculate_progress(enrollment):
    total = enrollment.workshop.lessons.count()
    if not total:
        return Decimal("0.00")
    completed = enrollment.lesson_progress.filter(is_completed=True).count()
    return (Decimal(completed) / Decimal(total) * Decimal("100")).quantize(Decimal("1.00"))
