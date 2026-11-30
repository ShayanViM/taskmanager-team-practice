import unittest

from task import tasks, complete_task


class TestCompleteTask(unittest.TestCase):

    def setUp(self):
        self.original_tasks = [task.copy() for task in tasks]

    def tearDown(self):
        tasks[:] = self.original_tasks

    def test_existing_task(self):
        result = complete_task(2)

        self.assertTrue(result)

        task = next(t for t in tasks if t["id"] == 2)
        self.assertEqual(task["status"], "done")

    def test_nonexistent_task(self):
        self.assertFalse(complete_task(999))

    def test_unrelated_tasks_unchanged(self):
        original_status = tasks[2]["status"]

        complete_task(2)

        self.assertEqual(tasks[2]["status"], original_status)


if __name__ == "__main__":
    unittest.main()
