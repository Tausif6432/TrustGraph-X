def trust_score(ai, source):
    if ai is None:
        ai = 0

    if source is None:
        source = 0

    return (0.6 * ai) + (0.4 * source)
