def ballot(effect_per_session, effect_sd, p_pos, a_name, b_name):
    points10 = 250 * effect_per_session
    points_sd10 = 250 * effect_sd
    lower = points10 - 1.96 * points_sd10
    upper = points10 + 1.96 * points_sd10
    magnitude_value = abs(points10)
    if magnitude_value < 2:
        magnitude = "tiny"
    elif magnitude_value < 5:
        magnitude = "small"
    elif magnitude_value <= 10:
        magnitude = "moderate"
    else:
        magnitude = "large"
    certainty_value = max(p_pos, 1 - p_pos)
    if certainty_value >= 0.95:
        certainty = "strong"
    elif certainty_value >= 0.80:
        certainty = "moderate"
    elif certainty_value >= 0.65:
        certainty = "weak"
    else:
        certainty = "cannot tell"
    winner = a_name if p_pos >= 0.5 else b_name
    other = b_name if p_pos >= 0.5 else a_name
    if certainty in ("strong", "moderate") and magnitude in ("moderate", "large"):
        recommendation = f"switch to {winner}"
    elif certainty == "strong" and magnitude in ("tiny", "small"):
        recommendation = "the effect appears real but small; use whichever you prefer"
    else:
        recommendation = "collect 2 more blocks before deciding"
    chance = max(p_pos, 1 - p_pos) * 100
    return (
        f"DECISION: {winner} came out ahead of {other} by about "
        f"{abs(points10):.1f} points per 10 sessions "
        f"(likely range {min(abs(lower), abs(upper)):.1f} to "
        f"{max(abs(lower), abs(upper)):.1f}). "
        f"Chance this is a real effect: {chance:.1f}%. "
        f"WEIGHING: {magnitude} size, {certainty} certainty. "
        f"RECOMMENDATION: {recommendation}. "
        f"Probability is approximate."
    )