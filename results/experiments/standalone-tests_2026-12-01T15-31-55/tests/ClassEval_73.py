import unittest


import unittest

class AgentTest_attack(unittest.TestCase):

    def test_attack_1(self):
        # Docstring example: attack 10 vs defense 2 deals 8 damage.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_2 = RPGCharacter('player 2', 100, 7, 2)
        player_1.attack(player_2)
        self.assertEqual(player_2.hp, 92)

    def test_attack_2(self):
        # Damage must offset the defense value: attack 10 vs defense 5 deals 5 damage.
        attacker = RPGCharacter('attacker', 100, 10, 3)
        defender = RPGCharacter('defender', 100, 7, 5)
        attacker.attack(defender)
        self.assertEqual(defender.hp, 95)

    def test_attack_3(self):
        # The attacker's own hp must not change when it attacks.
        attacker = RPGCharacter('attacker', 100, 10, 3)
        defender = RPGCharacter('defender', 100, 7, 2)
        attacker.attack(defender)
        self.assertEqual(attacker.hp, 100)

    def test_attack_4(self):
        # Repeated attacks accumulate damage: two hits of 8 damage each.
        attacker = RPGCharacter('attacker', 100, 10, 3)
        defender = RPGCharacter('defender', 100, 7, 2)
        attacker.attack(defender)
        attacker.attack(defender)
        self.assertEqual(defender.hp, 84)

    def test_attack_5(self):
        # A lethal attack leaves the target not alive (hp no longer above 0).
        attacker = RPGCharacter('attacker', 100, 10, 3)
        defender = RPGCharacter('defender', 5, 7, 2)
        attacker.attack(defender)
        self.assertFalse(defender.is_alive())

import unittest

class AgentTest_heal(unittest.TestCase):

    def test_heal_1(self):
        # Docstring example: healing from 93 hp caps at the max of 100.
        player_1 = RPGCharacter('player 1', 93, 10, 3)
        self.assertEqual(player_1.heal(), 100)

    def test_heal_2(self):
        # Healing restores 10 hp when well below the max.
        player_1 = RPGCharacter('player 1', 50, 10, 3)
        self.assertEqual(player_1.heal(), 60)

    def test_heal_3(self):
        # The stored hp is updated by the heal, not just the return value.
        player_1 = RPGCharacter('player 1', 50, 10, 3)
        player_1.heal()
        self.assertEqual(player_1.hp, 60)

    def test_heal_4(self):
        # Healing a character already at max hp leaves hp at 100.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        self.assertEqual(player_1.heal(), 100)
        self.assertEqual(player_1.hp, 100)

    def test_heal_5(self):
        # Repeated heals add 10 each time until the max of 100 is reached, then stay capped.
        player_1 = RPGCharacter('player 1', 80, 10, 3)
        self.assertEqual(player_1.heal(), 90)
        self.assertEqual(player_1.heal(), 100)
        self.assertEqual(player_1.heal(), 100)
        self.assertEqual(player_1.hp, 100)

class AgentTest_level_up(unittest.TestCase):

    def test_level_up_1(self):
        # Docstring example: leveling up a level 1 character returns (2, 120, 15, 8).
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        self.assertEqual(player_1.level_up(), (2, 120, 15, 8))

    def test_level_up_2(self):
        # The stored attributes are updated, not just the returned tuple.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.level_up()
        self.assertEqual(player_1.level, 2)
        self.assertEqual(player_1.hp, 120)
        self.assertEqual(player_1.attack_power, 15)
        self.assertEqual(player_1.defense, 8)
        self.assertEqual(player_1.exp, 0)

    def test_level_up_3(self):
        # Repeated level ups accumulate: two level ups add 40 hp, 10 attack and 10 defense.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.level_up()
        result = player_1.level_up()
        self.assertEqual(result, (3, 140, 20, 13))
        self.assertEqual(player_1.level, 3)
        self.assertEqual(player_1.hp, 140)
        self.assertEqual(player_1.attack_power, 20)
        self.assertEqual(player_1.defense, 13)

    def test_level_up_4(self):
        # Leveling up from level 99 reaches the max level of 100.
        player_1 = RPGCharacter('player 1', 100, 10, 3, level=99)
        result = player_1.level_up()
        self.assertEqual(result, (100, 120, 15, 8))
        self.assertEqual(player_1.level, 100)

    def test_level_up_5(self):
        # The max level is 100: a character already at level 100 stays at level 100.
        player_1 = RPGCharacter('player 1', 100, 10, 3, level=100)
        result = player_1.level_up()
        self.assertEqual(result[0], 100)
        self.assertEqual(player_1.level, 100)

import unittest

class AgentTest_gain_exp(unittest.TestCase):

    def test_gain_exp_1(self):
        # Docstring example: gaining 1100 exp from level 1 overflows through levels 1-4
        # (costs 100, 200, 300, 400) and leaves 100 exp at level 5 (cost 500).
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.gain_exp(1100)
        self.assertEqual(player_1.exp, 100)
        self.assertEqual(player_1.level, 5)

    def test_gain_exp_2(self):
        # Gaining less than the threshold (100 * current level) adds exp without levelling up.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.gain_exp(50)
        self.assertEqual(player_1.exp, 50)
        self.assertEqual(player_1.level, 1)

    def test_gain_exp_3(self):
        # Gaining exactly the threshold for level 1 (100 exp) levels up to level 2 with zero exp left.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.gain_exp(100)
        self.assertEqual(player_1.level, 2)
        self.assertEqual(player_1.exp, 0)

    def test_gain_exp_4(self):
        # Experience accumulates across multiple calls until the level-up threshold is reached.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.gain_exp(60)
        self.assertEqual(player_1.level, 1)
        self.assertEqual(player_1.exp, 60)
        player_1.gain_exp(40)
        self.assertEqual(player_1.level, 2)
        self.assertEqual(player_1.exp, 0)

    def test_gain_exp_5(self):
        # A level up triggered by gain_exp applies the level_up stat increases:
        # hp +20, attack power +5, defense +5.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        player_1.gain_exp(100)
        self.assertEqual(player_1.level, 2)
        self.assertEqual(player_1.hp, 120)
        self.assertEqual(player_1.attack_power, 15)
        self.assertEqual(player_1.defense, 8)

import unittest

class AgentTest_is_alive(unittest.TestCase):

    def test_is_alive_1(self):
        # Docstring example: a character with 100 hp is alive.
        player_1 = RPGCharacter('player 1', 100, 10, 3)
        self.assertIs(player_1.is_alive(), True)

    def test_is_alive_2(self):
        # Boundary: hp just above 0 (1 hp) means the character is still alive.
        player_1 = RPGCharacter('player 1', 1, 10, 3)
        self.assertIs(player_1.is_alive(), True)

    def test_is_alive_3(self):
        # Boundary: hp exactly 0 is not larger than 0, so the character is not alive.
        player_1 = RPGCharacter('player 1', 0, 10, 3)
        self.assertIs(player_1.is_alive(), False)

    def test_is_alive_4(self):
        # Negative hp is not larger than 0, so the character is not alive.
        player_1 = RPGCharacter('player 1', -15, 10, 3)
        self.assertIs(player_1.is_alive(), False)

    def test_is_alive_5(self):
        # Attack of 10 vs defense 2 deals 8 damage: hp 10 -> 2 (alive), then -> -6 (not alive).
        attacker = RPGCharacter('attacker', 100, 10, 3)
        defender = RPGCharacter('defender', 10, 7, 2)
        attacker.attack(defender)
        self.assertIs(defender.is_alive(), True)
        attacker.attack(defender)
        self.assertIs(defender.is_alive(), False)