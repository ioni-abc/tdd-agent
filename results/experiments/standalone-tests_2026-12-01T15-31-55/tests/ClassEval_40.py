import unittest


import unittest

class AgentTest_get_BMI(unittest.TestCase):

    def test_get_BMI_1(self):
        # Example from the get_BMI docstring
        fitnessTracker = FitnessTracker(1.8, 70, 20, "male")
        self.assertAlmostEqual(fitnessTracker.get_BMI(), 21.604938271604937, places=12)

    def test_get_BMI_2(self):
        # BMI = weight / height^2 = 70 / 1.75^2 = 22.857142...
        fitnessTracker = FitnessTracker(1.75, 70, 30, "male")
        self.assertAlmostEqual(fitnessTracker.get_BMI(), 70 / (1.75 ** 2), places=6)

    def test_get_BMI_3(self):
        # BMI is computed from height and weight only, so sex must not change the result
        male = FitnessTracker(1.6, 55, 25, "male")
        female = FitnessTracker(1.6, 55, 25, "female")
        self.assertAlmostEqual(male.get_BMI(), female.get_BMI(), places=12)

    def test_get_BMI_4(self):
        # BMI is computed from height and weight only, so age must not change the result
        young = FitnessTracker(1.7, 80, 18, "female")
        old = FitnessTracker(1.7, 80, 70, "female")
        self.assertAlmostEqual(young.get_BMI(), old.get_BMI(), places=12)

    def test_get_BMI_5(self):
        # Integer inputs: 70 / 2^2 = 17.5, and the result should be a float
        fitnessTracker = FitnessTracker(2, 70, 20, "male")
        result = fitnessTracker.get_BMI()
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 17.5, places=12)

import unittest

class AgentTest_condition_judge(unittest.TestCase):

    def test_condition_judge_1(self):
        # Male, BMI = 90 / 1.6^2 = 35.16, above the male range 20-25 -> too fat -> 1
        fitnessTracker = FitnessTracker(1.6, 90, 30, "male")
        self.assertEqual(fitnessTracker.condition_judge(), 1)

    def test_condition_judge_2(self):
        # Male, BMI = 50 / 1.8^2 = 15.43, below the male range 20-25 -> too thin -> -1
        fitnessTracker = FitnessTracker(1.8, 50, 30, "male")
        self.assertEqual(fitnessTracker.condition_judge(), -1)

    def test_condition_judge_3(self):
        # Male, BMI = 67 / 1.75^2 = 21.88, inside the male range 20-25 -> normal -> 0
        fitnessTracker = FitnessTracker(1.75, 67, 30, "male")
        self.assertEqual(fitnessTracker.condition_judge(), 0)

    def test_condition_judge_4(self):
        # BMI = 62 / 1.6^2 = 24.22 is above the female range 19-24 (too fat -> 1),
        # but inside the male range 20-25 (normal -> 0); the sex must affect the result
        female = FitnessTracker(1.6, 62, 30, "female")
        male = FitnessTracker(1.6, 62, 30, "male")
        self.assertEqual(female.condition_judge(), 1)
        self.assertEqual(male.condition_judge(), 0)

    def test_condition_judge_5(self):
        # Female, BMI = 45 / 1.6^2 = 17.58, below the female range 19-24 -> too thin -> -1
        fitnessTracker = FitnessTracker(1.6, 45, 30, "female")
        result = fitnessTracker.condition_judge()
        self.assertIsInstance(result, int)
        self.assertEqual(result, -1)

import unittest

class AgentTest_calculate_calorie_intake(unittest.TestCase):

    def test_calculate_calorie_intake_1(self):
        # Example from the calculate_calorie_intake docstring
        # Male, BMR = 10*70 + 6.25*1.8 - 5*20 + 5 = 616.25
        # BMI = 21.6 is below the male range 20-25 -> too thin -> BMR * 1.6 = 986.0
        fitnessTracker = FitnessTracker(1.8, 70, 20, "male")
        self.assertAlmostEqual(fitnessTracker.calculate_calorie_intake(), 986.0, places=6)

    def test_calculate_calorie_intake_2(self):
        # Male, BMR = 10*67 + 6.25*1.75 - 5*30 + 5 = 535.9375
        # BMI = 21.88 is inside the male range 20-25 -> normal -> BMR * 1.4 = 750.3125
        fitnessTracker = FitnessTracker(1.75, 67, 30, "male")
        self.assertAlmostEqual(fitnessTracker.calculate_calorie_intake(), 750.3125, places=6)

    def test_calculate_calorie_intake_3(self):
        # Male, BMR = 10*90 + 6.25*1.6 - 5*30 + 5 = 765.0
        # BMI = 35.16 is above the male range 20-25 -> too fat -> BMR * 1.2 = 918.0
        fitnessTracker = FitnessTracker(1.6, 90, 30, "male")
        self.assertAlmostEqual(fitnessTracker.calculate_calorie_intake(), 918.0, places=6)

    def test_calculate_calorie_intake_4(self):
        # Female, BMR = 10*62 + 6.25*1.6 - 5*30 - 161 = 319.0
        # BMI = 24.22 is above the female range 19-24 -> too fat -> BMR * 1.2 = 382.8
        fitnessTracker = FitnessTracker(1.6, 62, 30, "female")
        self.assertAlmostEqual(fitnessTracker.calculate_calorie_intake(), 382.8, places=6)

    def test_calculate_calorie_intake_5(self):
        # Female, BMR = 10*45 + 6.25*1.6 - 5*30 - 161 = 149.0
        # BMI = 17.58 is below the female range 19-24 -> too thin -> BMR * 1.6 = 238.4
        fitnessTracker = FitnessTracker(1.6, 45, 30, "female")
        result = fitnessTracker.calculate_calorie_intake()
        self.assertIsInstance(result, float)
        self.assertAlmostEqual(result, 238.4, places=6)