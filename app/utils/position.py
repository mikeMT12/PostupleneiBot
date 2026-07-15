def format_position_change(old_pos: int | None, new_pos: int | None) -> str:
    if old_pos is None and new_pos is None:
        return "Не найден в списках ❌"

    if old_pos is None and new_pos is not None:
        return f"{new_pos} (🆕 Впервые в списке)"

    if old_pos is not None and new_pos is None:
        return f"Не найден ❌ (был на {old_pos} месте)"

    # Both old_pos and new_pos are present
    diff = old_pos - new_pos
    if diff > 0:
        return f"{old_pos} ➔ {new_pos} (🟢 +{diff} мест вверх!)"
    elif diff < 0:
        return f"{old_pos} ➔ {new_pos} (🔴 {abs(diff)} мест вниз)"
    else:
        return f"{new_pos} (⚪️ Без изменений)"
