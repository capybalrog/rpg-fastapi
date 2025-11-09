from app.core.magic_numbers import DEFAULTS
from fastapi import APIRouter
from app.schemas.annotations.dice import AmountParam, ModifierParam, SidesParam
from app.schemas.dice import DiceRollResponse, StatsStringResponse
from app.services.dice.dice import roll_once, stats_to_string

router = APIRouter(tags=["dice"])


@router.get("/roll/", response_model=DiceRollResponse)
async def roll_dice(
    sides: SidesParam = DEFAULTS["dice_sides"],
    amount: AmountParam = DEFAULTS["dice_amount"],
    modifier: ModifierParam = DEFAULTS["roll_modifier"],
) -> DiceRollResponse:
    """
    Бросок кубика с заданными параметрами.

    Параметры:
    - sides: количество граней кубика (не меньше 2)
    - amount: количество самих кубиков (по умолчанию 1)
    - modifier: модификатор к броску (по умолчанию 0)
    """

    # TODO: когда будет бот, отправлять в details сообщение пользователя.
    result = roll_once(sides=sides, amount=amount, modifier=modifier)
    details = f"{amount}d{sides} + {modifier}" if modifier != 0 else f"{amount}d{sides}"

    return DiceRollResponse(
        result=result, details=details, sides=sides, modifier=modifier, amount=amount
    )


@router.get("/stats/", response_model=StatsStringResponse)
async def generate_stats_as_string() -> StatsStringResponse:
    """
    Бросок кубика для генераци характеристик.

    Возвращает строку из шести цифр от 3 до 18.
    """
    return StatsStringResponse(stats=stats_to_string())
