"""A25 assertion shared with positive/negative tests. No browser or network."""
from collections.abc import Mapping

def dong_is_inter_not_playfair(fonts):
    """Accept only real, custom Inter glyphs for an isolated U+20AB probe.
    Empty observations, malformed data and synthesized/wrong fallbacks fail.
    This predicate must not be applied to a mixed string containing digits.
    """
    if not isinstance(fonts, (list, tuple)) or not fonts:
        return False
    active = []
    for item in fonts:
        if not isinstance(item, Mapping):
            return False
        count = item.get("glyphCount")
        if isinstance(count, bool) or not isinstance(count, (int, float)) or count < 0:
            return False
        if count > 0:
            active.append(item)
    return bool(active) and all(
        x.get("isCustomFont") is True
        and isinstance(x.get("familyName"), str)
        and x["familyName"].strip().casefold() in {"inter", "ctinter", "inter variable"}
        for x in active
    )
