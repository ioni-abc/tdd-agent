import unittest


import unittest

class AgentTest_add_user(unittest.TestCase):

    def setUp(self):
        self.system = SignInSystem()

    def test_add_user_1(self):
        # Adding a new user returns True.
        self.assertTrue(self.system.add_user("mike"))

    def test_add_user_2(self):
        # Adding a user that already exists returns False.
        self.system.add_user("mike")
        self.assertFalse(self.system.add_user("mike"))

    def test_add_user_3(self):
        # A newly added user starts in the not-signed-in state (False).
        self.system.add_user("jack")
        self.assertIn("jack", self.system.users)
        self.assertIs(self.system.users["jack"], False)
        self.assertFalse(self.system.check_sign_in("jack"))

    def test_add_user_4(self):
        # Several different users can be added, each returning True.
        self.assertTrue(self.system.add_user("a"))
        self.assertTrue(self.system.add_user("b"))
        self.assertTrue(self.system.add_user("mike"))
        self.assertEqual(set(self.system.users.keys()), {"a", "b", "mike"})

    def test_add_user_5(self):
        # A rejected duplicate add does not create a second entry.
        self.system.add_user("mike")
        self.system.add_user("mike")
        self.assertEqual(len(self.system.users), 1)
        self.assertIn("mike", self.system.users)

import unittest

class AgentTest_sign_in(unittest.TestCase):

    def setUp(self):
        self.system = SignInSystem()

    def test_sign_in_1(self):
        # Signing in an existing user returns True.
        self.system.add_user("mike")
        self.assertTrue(self.system.sign_in("mike"))

    def test_sign_in_2(self):
        # Signing in a user that does not exist returns False.
        self.assertFalse(self.system.sign_in("ghost"))

    def test_sign_in_3(self):
        # Signing in an existing user changes its state to True.
        self.system.add_user("jack")
        self.system.sign_in("jack")
        self.assertIs(self.system.users["jack"], True)
        self.assertTrue(self.system.check_sign_in("jack"))

    def test_sign_in_4(self):
        # Signing in a non-existent name returns False, does not add the user,
        # and leaves the existing user's state unchanged.
        self.system.add_user("mike")
        self.assertFalse(self.system.sign_in("mik"))
        self.assertNotIn("mik", self.system.users)
        self.assertIs(self.system.users["mike"], False)

    def test_sign_in_5(self):
        # Signing in one user does not change the state of other users.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.sign_in("a")
        self.assertTrue(self.system.check_sign_in("a"))
        self.assertFalse(self.system.check_sign_in("b"))
        self.assertIs(self.system.users["b"], False)

import unittest

class AgentTest_check_sign_in(unittest.TestCase):

    def setUp(self):
        self.system = SignInSystem()

    def test_check_sign_in_1(self):
        # Checking a user that does not exist returns False.
        self.assertFalse(self.system.check_sign_in("ghost"))

    def test_check_sign_in_2(self):
        # A user who has been added but not signed in returns False.
        self.system.add_user("jack")
        self.assertFalse(self.system.check_sign_in("jack"))

    def test_check_sign_in_3(self):
        # After a user is signed in, checking them returns True.
        self.system.add_user("jack")
        self.system.sign_in("jack")
        self.assertTrue(self.system.check_sign_in("jack"))

    def test_check_sign_in_4(self):
        # Repeated checks give the same result for both signed-in and not-signed-in users.
        self.system.add_user("signed")
        self.system.add_user("unsigned")
        self.system.sign_in("signed")
        for _ in range(3):
            self.assertTrue(self.system.check_sign_in("signed"))
            self.assertFalse(self.system.check_sign_in("unsigned"))

    def test_check_sign_in_5(self):
        # Among several users, only the one that was signed in reports True.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.add_user("c")
        self.system.sign_in("b")
        self.assertFalse(self.system.check_sign_in("a"))
        self.assertTrue(self.system.check_sign_in("b"))
        self.assertFalse(self.system.check_sign_in("c"))

import unittest

class AgentTest_all_signed_in(unittest.TestCase):

    def setUp(self):
        self.system = SignInSystem()

    def test_all_signed_in_1(self):
        # A single user who has signed in means all users are signed in.
        self.system.add_user("jack")
        self.system.sign_in("jack")
        self.assertTrue(self.system.all_signed_in())

    def test_all_signed_in_2(self):
        # A single user who has been added but not signed in means not all users are signed in.
        self.system.add_user("jack")
        self.assertFalse(self.system.all_signed_in())

    def test_all_signed_in_3(self):
        # If at least one of several users is not signed in, the result is False.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.add_user("c")
        self.system.sign_in("a")
        self.system.sign_in("c")
        self.assertFalse(self.system.all_signed_in())

    def test_all_signed_in_4(self):
        # When every one of several users has signed in, the result is True.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.add_user("c")
        self.system.sign_in("a")
        self.system.sign_in("b")
        self.system.sign_in("c")
        self.assertTrue(self.system.all_signed_in())

    def test_all_signed_in_5(self):
        # Signing in a non-existent user does not make the unsigned existing user count as signed in,
        # and adding a new unsigned user after everyone signed in makes the result False.
        self.system.add_user("mike")
        self.assertFalse(self.system.sign_in("ghost"))
        self.assertFalse(self.system.all_signed_in())
        self.system.sign_in("mike")
        self.assertTrue(self.system.all_signed_in())
        self.assertTrue(self.system.add_user("jack"))
        self.assertFalse(self.system.all_signed_in())

class AgentTest_all_not_signed_in(unittest.TestCase):

    def setUp(self):
        self.system = SignInSystem()

    def test_all_not_signed_in_1(self):
        # With no users in the system, the result is an empty list.
        result = self.system.all_not_signed_in()
        self.assertIsInstance(result, list)
        self.assertEqual(result, [])

    def test_all_not_signed_in_2(self):
        # Users who were added and never signed in are all listed.
        self.system.add_user("a")
        self.system.add_user("b")
        self.assertEqual(self.system.all_not_signed_in(), ["a", "b"])

    def test_all_not_signed_in_3(self):
        # A signed-in user is excluded from the list; the others remain.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.sign_in("a")
        self.assertEqual(self.system.all_not_signed_in(), ["b"])

    def test_all_not_signed_in_4(self):
        # When every user has signed in, the list is empty.
        self.system.add_user("a")
        self.system.add_user("b")
        self.system.sign_in("a")
        self.system.sign_in("b")
        self.assertEqual(self.system.all_not_signed_in(), [])

    def test_all_not_signed_in_5(self):
        # A failed sign-in for a non-existent user does not add it to the list,
        # and the existing unsigned user is still the only entry.
        self.system.add_user("mike")
        self.assertFalse(self.system.sign_in("ghost"))
        self.assertEqual(self.system.all_not_signed_in(), ["mike"])