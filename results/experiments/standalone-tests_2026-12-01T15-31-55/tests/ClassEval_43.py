import unittest


import unittest

class AgentTest_add_employee(unittest.TestCase):

    def setUp(self):
        self.hrms = HRManagementSystem()

    def test_add_employee_1(self):
        # Adding a new employee returns True.
        result = self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.assertIs(result, True)

    def test_add_employee_2(self):
        # Adding an employee whose id is already present returns False.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.assertIs(result, False)

    def test_add_employee_3(self):
        # A rejected duplicate add must not overwrite the existing employee's information.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.add_employee(1, 'Jane', 'Engineer', 'IT', 50000)
        self.assertIs(result, False)
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        )

    def test_add_employee_4(self):
        # After a successful add, the employee's information is retrievable with the given values.
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.assertEqual(
            self.hrms.get_employee(2),
            {'name': 'Alice', 'position': 'Analyst', 'department': 'Finance', 'salary': 75000}
        )

    def test_add_employee_5(self):
        # Adding several employees with distinct ids succeeds for each and keeps them all.
        self.assertIs(self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000), True)
        self.assertIs(self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000), True)
        self.assertIs(self.hrms.add_employee(3, 'Bob', 'Developer', 'IT', 90000), True)
        self.assertEqual(set(self.hrms.employees.keys()), {1, 2, 3})
        self.assertEqual(
            self.hrms.get_employee(3),
            {'name': 'Bob', 'position': 'Developer', 'department': 'IT', 'salary': 90000}
        )

import unittest

class AgentTest_remove_employee(unittest.TestCase):

    def setUp(self):
        self.hrms = HRManagementSystem()

    def test_remove_employee_1(self):
        # Removing an employee who is in the system returns True.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.remove_employee(1)
        self.assertIs(result, True)

    def test_remove_employee_2(self):
        # Removing an employee who is not in the system returns False.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.remove_employee(2)
        self.assertIs(result, False)

    def test_remove_employee_3(self):
        # After an employee is removed, they are no longer in the system.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.remove_employee(1)
        self.assertIs(self.hrms.get_employee(1), False)
        self.assertNotIn(1, self.hrms.employees)

    def test_remove_employee_4(self):
        # Removing one employee leaves the other employees' information unchanged.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.hrms.add_employee(3, 'Bob', 'Developer', 'IT', 90000)
        self.assertIs(self.hrms.remove_employee(2), True)
        self.assertEqual(set(self.hrms.employees.keys()), {1, 3})
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        )
        self.assertEqual(
            self.hrms.get_employee(3),
            {'name': 'Bob', 'position': 'Developer', 'department': 'IT', 'salary': 90000}
        )

    def test_remove_employee_5(self):
        # Removing the same employee a second time returns False, since they are already gone.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.assertIs(self.hrms.remove_employee(1), True)
        self.assertIs(self.hrms.remove_employee(1), False)

import unittest

class AgentTest_get_employee(unittest.TestCase):

    def setUp(self):
        self.hrms = HRManagementSystem()

    def test_get_employee_1(self):
        # Getting an employee who was added returns their information with the given values.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        )

    def test_get_employee_2(self):
        # Getting an employee id that is not in the system returns False.
        self.assertIs(self.hrms.get_employee(1), False)

    def test_get_employee_3(self):
        # With several employees present, get_employee returns the information of the requested one only.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.hrms.add_employee(3, 'Bob', 'Developer', 'IT', 90000)
        self.assertEqual(
            self.hrms.get_employee(2),
            {'name': 'Alice', 'position': 'Analyst', 'department': 'Finance', 'salary': 75000}
        )

    def test_get_employee_4(self):
        # After an employee is removed, getting that employee returns False.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.remove_employee(1)
        self.assertIs(self.hrms.get_employee(1), False)

    def test_get_employee_5(self):
        # An employee already stored in the system is returned exactly as stored.
        self.hrms.employees = {
            1: {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        }
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        )

import unittest

class AgentTest_update_employee(unittest.TestCase):

    def setUp(self):
        self.hrms = HRManagementSystem()

    def test_update_employee_1(self):
        # Updating an employee who is in the system returns True.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.update_employee(
            1, {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 20000}
        )
        self.assertIs(result, True)

    def test_update_employee_2(self):
        # Updating an employee id that is not in the system returns False and does not add that employee.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        result = self.hrms.update_employee(
            2, {'name': 'Alice', 'position': 'Analyst', 'department': 'Finance', 'salary': 75000}
        )
        self.assertIs(result, False)
        self.assertNotIn(2, self.hrms.employees)
        self.assertIs(self.hrms.get_employee(2), False)

    def test_update_employee_3(self):
        # After a successful update, the employee's information reflects the new values.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.update_employee(
            1, {'name': 'John', 'position': 'Director', 'department': 'Marketing', 'salary': 120000}
        )
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Director', 'department': 'Marketing', 'salary': 120000}
        )

    def test_update_employee_4(self):
        # Updating one employee leaves the other employees' information unchanged.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.hrms.add_employee(3, 'Bob', 'Developer', 'IT', 90000)
        self.assertIs(
            self.hrms.update_employee(
                2, {'name': 'Alice', 'position': 'Senior Analyst', 'department': 'Finance', 'salary': 80000}
            ),
            True
        )
        self.assertEqual(
            self.hrms.get_employee(1),
            {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000}
        )
        self.assertEqual(
            self.hrms.get_employee(3),
            {'name': 'Bob', 'position': 'Developer', 'department': 'IT', 'salary': 90000}
        )
        self.assertEqual(set(self.hrms.employees.keys()), {1, 2, 3})

    def test_update_employee_5(self):
        # Updating an employee who has been removed returns False.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.remove_employee(1)
        result = self.hrms.update_employee(
            1, {'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 20000}
        )
        self.assertIs(result, False)
        self.assertIs(self.hrms.get_employee(1), False)

import unittest

class AgentTest_list_employees(unittest.TestCase):

    def setUp(self):
        self.hrms = HRManagementSystem()

    @staticmethod
    def _entries(result):
        # The specification's example returns a dict keyed by employee id, while the
        # return description says "a list". Accept either form and compare the entries.
        if isinstance(result, dict):
            return list(result.values())
        return list(result)

    def test_list_employees_1(self):
        # With no employees in the system, the listing contains no employees.
        result = self.hrms.list_employees()
        self.assertEqual(len(self._entries(result)), 0)

    def test_list_employees_2(self):
        # With one employee, the listing contains that employee's information,
        # including the employee_ID field, as shown in the specification's example.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        entries = self._entries(self.hrms.list_employees())
        self.assertEqual(len(entries), 1)
        self.assertIn(
            {'employee_ID': 1, 'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000},
            entries
        )

    def test_list_employees_3(self):
        # With several employees, the listing contains every employee exactly once.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.hrms.add_employee(3, 'Bob', 'Developer', 'IT', 90000)
        entries = self._entries(self.hrms.list_employees())
        self.assertEqual(len(entries), 3)
        self.assertIn(
            {'employee_ID': 1, 'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000},
            entries
        )
        self.assertIn(
            {'employee_ID': 2, 'name': 'Alice', 'position': 'Analyst', 'department': 'Finance', 'salary': 75000},
            entries
        )
        self.assertIn(
            {'employee_ID': 3, 'name': 'Bob', 'position': 'Developer', 'department': 'IT', 'salary': 90000},
            entries
        )

    def test_list_employees_4(self):
        # Each listed entry's employee_ID matches the id under which that employee was added.
        self.hrms.add_employee(5, 'Carol', 'Designer', 'Marketing', 68000)
        self.hrms.add_employee(9, 'Dan', 'Tester', 'IT', 60000)
        entries = self._entries(self.hrms.list_employees())
        self.assertEqual(sorted(e['employee_ID'] for e in entries), [5, 9])
        for entry in entries:
            self.assertIn('name', entry)
            self.assertIn('position', entry)
            self.assertIn('department', entry)
            self.assertIn('salary', entry)

    def test_list_employees_5(self):
        # After an employee is removed, the listing no longer includes that employee,
        # while the remaining employees are still listed.
        self.hrms.add_employee(1, 'John', 'Manager', 'Sales', 100000)
        self.hrms.add_employee(2, 'Alice', 'Analyst', 'Finance', 75000)
        self.hrms.remove_employee(1)
        entries = self._entries(self.hrms.list_employees())
        self.assertEqual(len(entries), 1)
        self.assertNotIn(
            {'employee_ID': 1, 'name': 'John', 'position': 'Manager', 'department': 'Sales', 'salary': 100000},
            entries
        )
        self.assertIn(
            {'employee_ID': 2, 'name': 'Alice', 'position': 'Analyst', 'department': 'Finance', 'salary': 75000},
            entries
        )