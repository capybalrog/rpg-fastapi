from unittest.mock import patch

import pytest

from app.services.dice.dice import roll_all_stats, roll_once, roll_stat, stats_to_string


class TestRollOnce:
    @patch("app.services.dice.dice.random.randint")
    def test_roll_once_default_params(self, mock_randint):
        mock_randint.return_value = 3
        expected = 3

        result = roll_once(sides=6)

        assert result == expected
        mock_randint.assert_called_once_with(1, 6)

    @patch("app.services.dice.dice.random.randint")
    def test_roll_once_with_modifier(self, mock_randint):
        mock_randint.return_value = 4
        expected = 4 + 2  # 4 (roll) + 2 (modifier)

        result = roll_once(sides=6, modifier=2)

        assert result == expected
        mock_randint.assert_called_once_with(1, 6)

    @patch("app.services.dice.dice.random.randint")
    def test_roll_once_multiple_dice(self, mock_randint):
        mock_randint.return_value = 5
        expected = 5 * 3  # 5 (each roll) * 3 (amount)

        result = roll_once(sides=6, amount=3)

        assert result == expected
        assert mock_randint.call_count == 3
        mock_randint.assert_called_with(1, 6)

    @patch("app.services.dice.dice.random.randint")
    def test_roll_once_multiple_dice_with_modifier(self, mock_randint):
        mock_randint.return_value = 2
        expected = (2 * 4) + 3  # (2 (each roll) * 4 (amount)) + 3 (modifier)

        result = roll_once(sides=6, modifier=3, amount=4)

        assert result == expected
        assert mock_randint.call_count == 4
        mock_randint.assert_called_with(1, 6)


class TestRollStat:
    @patch("app.services.dice.dice.roll_once")
    def test_roll_stat_drop_lowest(self, mock_roll_once):
        mock_roll_once.side_effect = [1, 2, 3, 4]

        result = roll_stat()

        assert result == 9  # (2 + 3 + 4) = 9, 1 is dropped

    @patch("app.services.dice.dice.roll_once")
    def test_roll_stat_all_same_values(self, mock_roll_once):
        mock_roll_once.side_effect = [3, 3, 3, 3]

        result = roll_stat()

        assert result == 9  # (3 + 3 + 3) = 9, one is dropped

    @patch("app.services.dice.dice.roll_once")
    def test_roll_stat_with_varied_values(self, mock_roll_once):
        mock_roll_once.side_effect = [5, 2, 6, 1]

        result = roll_stat()

        assert result == 13  # (5 + 2 + 6) = 13, 1 is dropped

    @patch("app.services.dice.dice.roll_once")
    def test_roll_stat_minimum_case(self, mock_roll_once):
        mock_roll_once.side_effect = [1, 1, 1, 1]

        result = roll_stat()

        assert result == 3  # (1 + 1 + 1) = 3

    @patch("app.services.dice.dice.roll_once")
    def test_roll_stat_maximum_case(self, mock_roll_once):
        mock_roll_once.side_effect = [6, 6, 6, 6]

        result = roll_stat()

        assert result == 18  # (6 + 6 + 6) = 18


class TestRollAllStats:
    @patch("app.services.dice.dice.roll_stat")
    def test_roll_all_stats_returns_six_elements(self, mock_roll_stat):
        mock_roll_stat.return_value = 15  # Each stat will be 15, total 90

        result = roll_all_stats()

        assert len(result) == 6
        assert result == [15, 15, 15, 15, 15, 15]

    @patch("app.services.dice.dice.roll_stat")
    def test_roll_all_stats_meets_minimum_threshold(self, mock_roll_stat):
        # First attempt: sum = 72 (below threshold)
        # Second attempt: sum = 78 (above threshold)
        mock_roll_stat.side_effect = [12, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13]

        result = roll_all_stats()

        assert sum(result) == 78
        assert result == [13, 13, 13, 13, 13, 13]

    @patch("app.services.dice.dice.roll_stat")
    def test_roll_all_stats_exactly_meets_threshold(self, mock_roll_stat):
        # Return stats that sum to exactly 75
        mock_roll_stat.side_effect = [12, 13, 12, 13, 12, 13]  # Sum = 75

        result = roll_all_stats()

        assert sum(result) == 75
        assert result == [12, 13, 12, 13, 12, 13]


class TestStatsToString:
    def test_stats_to_string_with_provided_stats(self):
        """Тест с переданными характеристиками"""
        stats = [15, 12, 14, 10, 13, 11]
        expected = "15, 12, 14, 10, 13, 11"
        result = stats_to_string(stats)
        assert result == expected

    @patch("app.services.dice.dice.roll_all_stats")
    def test_stats_to_string_without_stats_calls_roll_all_stats(
        self, mock_roll_all_stats
    ):
        """Тест при отсутствии характеристик вызывает roll_all_stats"""
        mock_roll_all_stats.return_value = [14, 13, 12, 11, 10, 9]
        expected = "14, 13, 12, 11, 10, 9"
        result = stats_to_string()
        mock_roll_all_stats.assert_called_once()
        assert result == expected
