import unittest


import unittest

class AgentTest_get_target_temperature(unittest.TestCase):

    def test_get_target_temperature_1(self):
        # Example from the docstring
        thermostat = Thermostat(20.4, 37.5, 'cool')
        self.assertEqual(thermostat.get_target_temperature(), 37.5)

    def test_get_target_temperature_2(self):
        # Returns the target temperature, not the current temperature
        thermostat = Thermostat(25.0, 18.0, 'heat')
        result = thermostat.get_target_temperature()
        self.assertEqual(result, 18.0)
        self.assertNotEqual(result, 25.0)

    def test_get_target_temperature_3(self):
        # Reflects the target temperature held by the instance
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.target_temperature = 22.5
        self.assertEqual(thermostat.get_target_temperature(), 22.5)

    def test_get_target_temperature_4(self):
        # Calling the getter repeatedly does not change the stored target
        thermostat = Thermostat(20.4, 37.5, 'cool')
        first = thermostat.get_target_temperature()
        second = thermostat.get_target_temperature()
        self.assertEqual(first, 37.5)
        self.assertEqual(second, 37.5)
        self.assertEqual(thermostat.target_temperature, 37.5)

    def test_get_target_temperature_5(self):
        # Independent of the work mode and supports negative temperatures
        heat_thermostat = Thermostat(-10.0, -2.5, 'heat')
        cool_thermostat = Thermostat(-10.0, -2.5, 'cool')
        self.assertEqual(heat_thermostat.get_target_temperature(), -2.5)
        self.assertEqual(cool_thermostat.get_target_temperature(), -2.5)

class AgentTest_set_target_temperature(unittest.TestCase):

    def test_set_target_temperature_1(self):
        # Example from the docstring
        thermostat = Thermostat(20.4, 37.5, 'cool')
        thermostat.set_target_temperature(37.6)
        self.assertEqual(thermostat.target_temperature, 37.6)

    def test_set_target_temperature_2(self):
        # The new target is returned by the getter
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.set_target_temperature(24.5)
        self.assertEqual(thermostat.get_target_temperature(), 24.5)

    def test_set_target_temperature_3(self):
        # A later call replaces the previously set target
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.set_target_temperature(22.0)
        thermostat.set_target_temperature(26.0)
        self.assertEqual(thermostat.target_temperature, 26.0)
        self.assertEqual(thermostat.get_target_temperature(), 26.0)

    def test_set_target_temperature_4(self):
        # Negative temperatures are stored as given
        thermostat = Thermostat(-10.0, -5.0, 'heat')
        thermostat.set_target_temperature(-2.5)
        self.assertEqual(thermostat.target_temperature, -2.5)
        self.assertEqual(thermostat.get_target_temperature(), -2.5)

    def test_set_target_temperature_5(self):
        # Setting the target does not change the current temperature or the mode
        thermostat = Thermostat(20.4, 37.5, 'cool')
        thermostat.set_target_temperature(30.0)
        self.assertEqual(thermostat.current_temperature, 20.4)
        self.assertEqual(thermostat.mode, 'cool')

import unittest

class AgentTest_get_mode(unittest.TestCase):

    def test_get_mode_1(self):
        # Returns the mode the instance was created with
        thermostat = Thermostat(20.4, 37.5, 'cool')
        self.assertEqual(thermostat.get_mode(), 'cool')

    def test_get_mode_2(self):
        # Returns 'heat' when the instance was created in heat mode
        thermostat = Thermostat(25.0, 18.0, 'heat')
        result = thermostat.get_mode()
        self.assertEqual(result, 'heat')
        self.assertIsInstance(result, str)

    def test_get_mode_3(self):
        # Reflects a mode changed through set_mode
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.set_mode('cool')
        self.assertEqual(thermostat.get_mode(), 'cool')

    def test_get_mode_4(self):
        # Calling the getter repeatedly does not change the stored mode
        thermostat = Thermostat(20.4, 37.5, 'cool')
        first = thermostat.get_mode()
        second = thermostat.get_mode()
        self.assertEqual(first, 'cool')
        self.assertEqual(second, 'cool')
        self.assertEqual(thermostat.mode, 'cool')

    def test_get_mode_5(self):
        # Returns the mode only, independent of the temperatures
        heat_thermostat = Thermostat(-10.0, -2.5, 'heat')
        cool_thermostat = Thermostat(-10.0, -2.5, 'cool')
        self.assertEqual(heat_thermostat.get_mode(), 'heat')
        self.assertEqual(cool_thermostat.get_mode(), 'cool')
        self.assertNotEqual(heat_thermostat.get_mode(), cool_thermostat.get_mode())

import unittest

class AgentTest_set_mode(unittest.TestCase):

    def test_set_mode_1(self):
        # Example from the docstring
        thermostat = Thermostat(20.4, 37.5, 'heat')
        thermostat.set_mode('cool')
        self.assertEqual(thermostat.mode, 'cool')

    def test_set_mode_2(self):
        # Switching from 'cool' to 'heat' updates the stored mode
        thermostat = Thermostat(25.0, 18.0, 'cool')
        thermostat.set_mode('heat')
        self.assertEqual(thermostat.mode, 'heat')
        self.assertIsInstance(thermostat.mode, str)

    def test_set_mode_3(self):
        # A later call replaces the previously set mode
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.set_mode('cool')
        thermostat.set_mode('heat')
        self.assertEqual(thermostat.mode, 'heat')
        self.assertEqual(thermostat.get_mode(), 'heat')

    def test_set_mode_4(self):
        # The new mode is returned by the getter
        thermostat = Thermostat(20.4, 37.5, 'heat')
        thermostat.set_mode('cool')
        self.assertEqual(thermostat.get_mode(), 'cool')

    def test_set_mode_5(self):
        # Setting the mode does not change the current or target temperature
        thermostat = Thermostat(20.4, 37.5, 'heat')
        thermostat.set_mode('cool')
        self.assertEqual(thermostat.current_temperature, 20.4)
        self.assertEqual(thermostat.target_temperature, 37.5)

import unittest

class AgentTest_auto_set_mode(unittest.TestCase):

    def test_auto_set_mode_1(self):
        # Example from the docstring: current (20.4) is lower than target (37.5), so mode becomes 'heat'
        thermostat = Thermostat(20.4, 37.5, 'cool')
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'heat')

    def test_auto_set_mode_2(self):
        # Current temperature higher than target, so the mode is set to 'cool'
        thermostat = Thermostat(25.0, 18.0, 'heat')
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'cool')
        self.assertEqual(thermostat.get_mode(), 'cool')

    def test_auto_set_mode_3(self):
        # Current temperature equal to target is not lower than target, so the mode is set to 'cool'
        thermostat = Thermostat(22.0, 22.0, 'heat')
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'cool')

    def test_auto_set_mode_4(self):
        # Result depends on the temperatures, not on the previous mode:
        # an already-matching mode is still correctly reported as 'heat'
        thermostat = Thermostat(20.0, 30.0, 'heat')
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'heat')

    def test_auto_set_mode_5(self):
        # Works with negative temperatures and reflects a changed target:
        # -10.0 is lower than -2.5 -> 'heat'; after target is lowered to -15.0 -> 'cool'
        thermostat = Thermostat(-10.0, -2.5, 'cool')
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'heat')
        thermostat.set_target_temperature(-15.0)
        thermostat.auto_set_mode()
        self.assertEqual(thermostat.mode, 'cool')

import unittest

class AgentTest_auto_check_conflict(unittest.TestCase):

    def test_auto_check_conflict_1(self):
        # Example from the docstring: 'cool' conflicts with current (20.4) < target (37.5),
        # so it returns False and the mode is adjusted to 'heat'
        thermostat = Thermostat(20.4, 37.5, 'cool')
        result = thermostat.auto_check_conflict()
        self.assertIs(result, False)
        self.assertEqual(thermostat.mode, 'heat')

    def test_auto_check_conflict_2(self):
        # 'heat' is consistent with current (20.0) < target (30.0), so it returns True
        # and the mode is left unchanged
        thermostat = Thermostat(20.0, 30.0, 'heat')
        result = thermostat.auto_check_conflict()
        self.assertIs(result, True)
        self.assertEqual(thermostat.mode, 'heat')

    def test_auto_check_conflict_3(self):
        # 'cool' is consistent with current (25.0) > target (18.0), so it returns True
        # and the mode is left unchanged
        thermostat = Thermostat(25.0, 18.0, 'cool')
        result = thermostat.auto_check_conflict()
        self.assertIs(result, True)
        self.assertEqual(thermostat.mode, 'cool')

    def test_auto_check_conflict_4(self):
        # 'heat' conflicts with current (25.0) > target (18.0), so it returns False
        # and the mode is adjusted to 'cool'
        thermostat = Thermostat(25.0, 18.0, 'heat')
        result = thermostat.auto_check_conflict()
        self.assertIs(result, False)
        self.assertEqual(thermostat.mode, 'cool')

    def test_auto_check_conflict_5(self):
        # Negative temperatures: 'cool' conflicts with current (-10.0) < target (-2.5),
        # so it returns False and the mode is adjusted to 'heat'
        thermostat = Thermostat(-10.0, -2.5, 'cool')
        result = thermostat.auto_check_conflict()
        self.assertIs(result, False)
        self.assertEqual(thermostat.mode, 'heat')

import unittest

class AgentTest_simulate_operation(unittest.TestCase):

    def test_simulate_operation_1(self):
        # Example from the docstring: 20.4 -> 37.5 in 'heat' mode takes 18 time units
        thermostat = Thermostat(20.4, 37.5, 'cool')
        result = thermostat.simulate_operation()
        self.assertEqual(result, 18)

    def test_simulate_operation_2(self):
        # The simulation runs until the target is reached, so the current temperature
        # ends at the target; the mode is set to 'heat' by auto_set_mode (20.4 < 37.5)
        thermostat = Thermostat(20.4, 37.5, 'cool')
        thermostat.simulate_operation()
        self.assertAlmostEqual(thermostat.current_temperature, 37.5, places=6)
        self.assertEqual(thermostat.mode, 'heat')

    def test_simulate_operation_3(self):
        # The mode is decided by auto_set_mode, not by the previous mode:
        # 25.0 > 18.0 gives 'cool', and the current temperature cools down to 18.0
        thermostat = Thermostat(25.0, 18.0, 'heat')
        result = thermostat.simulate_operation()
        self.assertEqual(thermostat.mode, 'cool')
        self.assertAlmostEqual(thermostat.current_temperature, 18.0, places=6)
        self.assertIsInstance(result, int)

    def test_simulate_operation_4(self):
        # Negative temperatures: -10.0 < -2.5 gives 'heat', and the simulation
        # warms the current temperature to -2.5; the returned time is an int
        thermostat = Thermostat(-10.0, -2.5, 'cool')
        result = thermostat.simulate_operation()
        self.assertEqual(thermostat.mode, 'heat')
        self.assertAlmostEqual(thermostat.current_temperature, -2.5, places=6)
        self.assertIsInstance(result, int)

    def test_simulate_operation_5(self):
        # The simulation changes the current temperature and mode, but does not
        # change the target temperature
        thermostat = Thermostat(20.4, 37.5, 'cool')
        thermostat.simulate_operation()
        self.assertEqual(thermostat.target_temperature, 37.5)
        self.assertEqual(thermostat.get_target_temperature(), 37.5)