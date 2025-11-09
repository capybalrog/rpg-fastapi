from typing import Optional

from app.core.magic_numbers import DEFAULTS
from pydantic import BaseModel
from app.schemas.annotations.dice import (
    DiceAmount,
    DiceResult,
    DiceSides,
    RollDescription,
    RollModifier,
    StatsList,
    StatsString,
)


class DiceRollResponse(BaseModel):
    """Возвращаемый ответ броска кубиков."""

    result: DiceResult
    details: Optional[RollDescription] = None
    sides: DiceSides
    modifier: RollModifier = DEFAULTS["roll_modifier"]
    amount: DiceAmount = DEFAULTS["dice_amount"]


class StatsResponse(BaseModel):
    """Возвращаемый ответ броска статов."""

    stats: StatsList
    stats_string: StatsString


class StatsStringResponse(BaseModel):
    """Возвращаемая строка с результатом броска статов."""

    stats: StatsString
