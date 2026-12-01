import unittest


import unittest

import io

from contextlib import redirect_stdout

class AgentTest_display(unittest.TestCase):

    def _capture(self, key, value):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
            context.display(key, value)
        return buffer.getvalue()

    def test_display_1(self):
        output = self._capture("C", "53231323")
        self.assertEqual(output.strip(), "Normal Guitar Playing -- Chord: C, Play Tune: 53231323")

    def test_display_2(self):
        output = self._capture("Em", "43231323")
        self.assertEqual(output.strip(), "Normal Guitar Playing -- Chord: Em, Play Tune: 43231323")

    def test_display_3(self):
        output = self._capture("F", "43231323")
        self.assertEqual(output.strip(), "Normal Guitar Playing -- Chord: F, Play Tune: 43231323")

    def test_display_4(self):
        output = self._capture("G", "63231323")
        self.assertEqual(output.strip(), "Normal Guitar Playing -- Chord: G, Play Tune: 63231323")

    def test_display_5(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
            context.display("C", "53231323")
            context.display("G", "63231323")
        lines = [line.strip() for line in buffer.getvalue().splitlines() if line.strip()]
        self.assertEqual(
            lines,
            [
                "Normal Guitar Playing -- Chord: C, Play Tune: 53231323",
                "Normal Guitar Playing -- Chord: G, Play Tune: 63231323",
            ],
        )

class AgentTest_interpret(unittest.TestCase):

    def test_interpret_1(self):
        context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        play_list = context.interpret(display=False)
        self.assertEqual(
            play_list,
            [
                {'Chord': 'C', 'Tune': '53231323'},
                {'Chord': 'Em', 'Tune': '43231323'},
                {'Chord': 'F', 'Tune': '43231323'},
                {'Chord': 'G', 'Tune': '63231323'},
            ],
        )

    def test_interpret_2(self):
        context = AutomaticGuitarSimulator("")
        self.assertEqual(context.interpret(), [])

    def test_interpret_3(self):
        context = AutomaticGuitarSimulator("   \t\n  ")
        self.assertEqual(context.interpret(), [])

    def test_interpret_4(self):
        context = AutomaticGuitarSimulator("C53231323 Em43231323 F43231323 G63231323")
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            context.interpret(display=False)
        self.assertEqual(buffer.getvalue().strip(), "")

    def test_interpret_5(self):
        context = AutomaticGuitarSimulator("C53231323 Em43231323")
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            context.interpret(display=True)
        output = buffer.getvalue()
        self.assertIn("C", output)
        self.assertIn("53231323", output)
        self.assertIn("Em", output)
        self.assertIn("43231323", output)