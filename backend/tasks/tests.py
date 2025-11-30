from django.test import TestCase
from .scoring import score_tasks, find_cycles


class ScoringTests(TestCase):

    def test_basic_scoring(self):
        tasks = [
            {
                "id": "1",
                "title": "Task 1",
                "due_date": "2030-01-10",
                "estimated_hours": 2,
                "importance": 5,
                "dependencies": []
            },
            {
                "id": "2",
                "title": "Task 2",
                "due_date": "2030-01-12",
                "estimated_hours": 4,
                "importance": 8,
                "dependencies": ["1"]
            },
        ]

        result = score_tasks(tasks)

        # Should return 2 tasks
        self.assertEqual(len(result), 2)

        # Score should be a float
        self.assertIsInstance(result[0]["score"], float)

    def test_cycle_detection(self):
        graph = {
            "A": ["B"],
            "B": ["C"],
            "C": ["A"],  # cycle A → B → C → A
        }

        cycles = find_cycles(graph)

        # Should detect at least one cycle
        self.assertGreaterEqual(len(cycles), 1)
        self.assertIn(["A", "B", "C", "A"], cycles)
