import random
from typing import Annotated

from app.schemas.annotations.dice import (
    DiceAmount,
    DiceSides,
    RollModifier,
    StatsList,
    StatValue,
)


def roll_once(
    sides: DiceSides, modifier: RollModifier = 0, amount: DiceAmount = 1
) -> int:
    """Бросок кубика(ов) с модификатором"""
    result = sum(random.randint(1, sides) for _ in range(amount)) + modifier
    return result


def roll_stat() -> StatValue:
    """Генерация одной характеристики (4d6 drop lowest)"""
    rolls = [roll_once(sides=6) for _ in range(4)]
    return sum(sorted(rolls)[1:])  # Бросаем 4d6 и отбрасываем наименьший


def roll_all_stats() -> StatsList:
    """Генерация всех 6 характеристик с минимальным порогом"""
    while True:
        stats = [roll_stat() for _ in range(6)]
        if sum(stats) >= 75:  # Минимальный порог для баланса
            return stats


def stats_to_string(stats: Annotated[StatsList, None] = None) -> str:
    """Преобразование характеристик в строку"""
    if stats is None:
        stats = roll_all_stats()
    return ", ".join(map(str, stats))
