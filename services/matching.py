def find_matches(items):
    """Mengembalikan daftar pasangan (score, lost_item, found_item) terurut dari skor tertinggi."""
    lost = [
        x
        for x in items
        if x["type"] == "Hilang" and x["status"] != "Selesai"
    ]
    found = [
        x
        for x in items
        if x["type"] == "Ditemukan" and x["status"] != "Selesai"
    ]

    matches = []
    for a in lost:
        for b in found:
            score = 0
            if a["category"] == b["category"]:
                score += 2
            words_a = set(a["name"].lower().split())
            words_b = set(b["name"].lower().split())
            if words_a & words_b:
                score += 2
            if a["location"].strip().lower() == b["location"].strip().lower():
                score += 1
            if score >= 2:
                matches.append((score, a, b))

    matches.sort(key=lambda x: x[0], reverse=True)
    return matches
