from django.test import TestCase
from tasks.scoring import score_tasks, suggest_top_tasks, find_cycles

class ScoringTests(TestCase):

    def test_basic_scoring(self):
        tasks = [
            {"id": "A", "title": "Task A", "importance": 5, "estimated_hours": 2, "due_date": None, "dependencies": []},
            {"id": "B", "title": "Task B", "importance": 9, "estimated_hours": 1, "due_date": None, "dependencies": []},
        ]
        scored = score_tasks(tasks)
        self.assertTrue(scored[1]["score"] > scored[0]["score"])

    def test_dependency_cycle_detection(self):
        graph = {
            "A": ["B"],
            "B": ["C"],
            "C": ["A"]
        }
        cycles = find_cycles(graph)
        self.assertTrue(len(cycles) > 0)

    def test_suggestion_returns_sorted(self):
        tasks = [
            {"id": "A", "importance": 1, "estimated_hours": 10, "due_date": None, "dependencies": []},
            {"id": "B", "importance": 10, "estimated_hours": 1, "due_date": None, "dependencies": []},
        ]
        result = suggest_top_tasks(tasks, None)
        self.assertEqual(result[0]["id"], "B")

    def test_no_cycle(self):
        graph = {
            "A": ["B"],
            "B": [],
            "C": ["A"]
        }
        cycles = find_cycles(graph)
        self.assertEqual(len(cycles), 0)
