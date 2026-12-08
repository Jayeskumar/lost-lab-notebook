import subprocess, sys, unittest
import adventure


class AdventureTests(unittest.TestCase):
    def test_every_target_exists(self):
        for key, node in adventure.STORY.items():
            for _, target in node.get("choices", []):
                self.assertIn(target, adventure.STORY, f"{key} -> {target}")

    def test_non_endings_have_choices(self):
        for key, node in adventure.STORY.items():
            if not node.get("ending"):
                self.assertTrue(node.get("choices"), key)

    def run_game(self, path):
        return subprocess.run(
            [sys.executable, "adventure.py", "--auto", path],
            capture_output=True, text=True, check=True,
        ).stdout

    def test_winning_path(self):
        self.assertIn("You win!", self.run_game("1,2,1,1"))

    def test_give_up_path(self):
        self.assertIn("The end.", self.run_game("2,2"))

    def test_invalid_choice_is_rejected(self):
        out = self.run_game("9,1,2,1,1")
        self.assertIn("Please enter a number from 1 to 2.", out)
        self.assertIn("You win!", out)


if __name__ == "__main__":
    unittest.main()
