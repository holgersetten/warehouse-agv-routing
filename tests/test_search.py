import unittest

from warehouse import Warehouse
from search import bfs, gbfs, astar

ALGORITHMS = [bfs, gbfs, astar]

class TestSearch(unittest.TestCase):

    # known optimal length of route
    def test_empty_warehouse(self):
        warehouse = Warehouse(10, 10, 0, seed=42)

        for algorithm in ALGORITHMS:
            result = algorithm(warehouse)

            self.assertEqual(result["status"], "SUCCESS")
            self.assertEqual(result["path_length"], 18)

    # impossible maps
    def test_blocked_start(self):
        warehouse = Warehouse(10, 10, 0, seed=42)
        warehouse.obstacles = {(0,8), (1,9)}

        for algorithm in ALGORITHMS:
            result = algorithm(warehouse)

            self.assertEqual(result["status"], "NO_PATH")
            self.assertIsNone(result["path"])

    # no collisions or illegal moves
    def test_path_validity(self):
        warehouse = Warehouse(10, 10, 0.2, seed=42)

        for algorithm in ALGORITHMS:
            result = algorithm(warehouse)
            self.assertEqual(result["status"], "SUCCESS")

            path = result["path"]

            self.assertEqual(path[0], warehouse.start)
            self.assertEqual(path[-1], warehouse.goal)
            self.assertEqual(result["path_length"], len(path) - 1)

            for state in path:
                self.assertTrue(warehouse.is_valid(state))

            for current, following in zip(path, path[1:]):
                self.assertIn(
                    following,
                    warehouse.get_neighbours(current)
                )

    # compares the algorithms on 100 maps (BFS and A* should always find the same optimal length of route, whereas GBFS never should
    # find a shorter path than BFS)
    def test_optimality(self):
        for seed in range(100):
            warehouse = Warehouse(20, 20, 0.2, seed=seed)

            b = bfs(warehouse)
            a = astar(warehouse)
            g = gbfs(warehouse)

            self.assertEqual(b["status"], a["status"])
            self.assertEqual(b["status"], g["status"])
            self.assertEqual(b["path_length"], a["path_length"])

            if b["status"] == "SUCCESS":
                self.assertGreaterEqual(
                    g["path_length"], b["path_length"]
                )


if __name__ == "__main__":
    unittest.main()