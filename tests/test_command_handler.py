import copy
import unittest
from unittest.mock import patch

from brain.command_handler import handle_command
from memory.memory_manager import memory


class CommandHandlerTests(unittest.TestCase):
    def setUp(self):
        # Keep tests away from the real memory.json
        self.backup = copy.deepcopy(memory)
        patcher = patch("memory.memory_manager.save_memory")
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(self.restore)

    def restore(self):
        memory.clear()
        memory.update(self.backup)

    def test_greeting(self):
        self.assertIn("Hello", handle_command("  HELLO "))

    def test_name_is_remembered(self):
        handle_command("my name is alex")
        self.assertIn("alex", handle_command("what is my name"))

    def test_preference_can_be_saved_and_deleted(self):
        handle_command("my favorite color is blue")
        self.assertIn("blue", handle_command("what is my favorite color"))
        self.assertIn("deleted", handle_command("delete my favorite color"))

    def test_unknown_command(self):
        self.assertIn("don't know", handle_command("make me a sandwich"))


if __name__ == "__main__":
    unittest.main()
