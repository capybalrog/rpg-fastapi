from unittest.mock import patch

from app.core.magic_numbers import DEFAULTS


class TestRollDiceEndpoint:
    @patch("app.api.v1.endpoints.dice.roll_once")
    def test_roll_dice_default_values(self, mock_roll_once, client):
        mock_roll_once.return_value = 10

        response = client.get("/roll/")

        assert response.status_code == 200

        data = response.json()

        expected_result = 10
        expected_details = f"1d{DEFAULTS['dice_sides']}"
        expected_sides = DEFAULTS["dice_sides"]
        expected_amount = DEFAULTS["dice_amount"]
        expected_modifier = DEFAULTS["roll_modifier"]

        assert data["result"] == expected_result
        assert data["details"] == expected_details
        assert data["sides"] == expected_sides
        assert data["amount"] == expected_amount
        assert data["modifier"] == expected_modifier

    @patch("app.api.v1.endpoints.dice.roll_once")
    def test_roll_dice_custom_values_with_modifier(self, mock_roll_once, client):
        mock_roll_once.return_value = 25

        sides = 10
        amount = 3
        modifier = 5

        response = client.get(
            f"/roll/?sides={sides}&amount={amount}&modifier={modifier}"
        )

        assert response.status_code == 200

        data = response.json()

        expected_result = 25
        expected_details = f"{amount}d{sides} + {modifier}"

        assert data["result"] == expected_result
        assert data["details"] == expected_details
        assert data["sides"] == sides
        assert data["amount"] == amount
        assert data["modifier"] == modifier

    @patch("app.api.v1.endpoints.dice.roll_once")
    def test_roll_dice_custom_values_without_modifier(self, mock_roll_once, client):
        mock_roll_once.return_value = 15

        sides = 8
        amount = 2
        modifier = 0

        response = client.get(
            f"/roll/?sides={sides}&amount={amount}&modifier={modifier}"
        )

        assert response.status_code == 200

        data = response.json()

        expected_result = 15
        expected_details = f"{amount}d{sides}"

        assert data["result"] == expected_result
        assert data["details"] == expected_details
        assert data["sides"] == sides
        assert data["amount"] == amount
        assert data["modifier"] == modifier


class TestGenerateStatsAsStringEndpoint:
    @patch("app.api.v1.endpoints.dice.stats_to_string")
    def test_generate_stats_as_string(self, mock_stats_to_string, client):
        expected_stats = "12, 15, 10, 18, 3, 14"
        mock_stats_to_string.return_value = expected_stats

        response = client.get("/stats/")

        assert response.status_code == 200

        data = response.json()

        assert "stats" in data
        assert data["stats"] == expected_stats

        mock_stats_to_string.assert_called_once()
