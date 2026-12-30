def registrar_leitura(leituras: list[float], valor: float, limite: int | None = None) -> list[float]:
    leituras.append(valor)
    if limite is not None and limite > 0:
        while len(leituras) > limite:
            leituras.pop(0)
    return leituras


def corrigir_leitura(leituras: list[float], indice: int, novo_valor: float) -> bool:
    if indice < 0 or indice >= len(leituras):
        return False
    leituras[indice] = novo_valor
    return True


def resumo_leituras(leituras: list[float]) -> dict[str, float | int | None]:
    if not leituras:
        return {"quantidade": 0, "min": None, "max": None, "media": None}
    return {
        "quantidade": len(leituras),
        "min": min(leituras),
        "max": max(leituras),
        "media": round(sum(leituras) / len(leituras), 2),
    }