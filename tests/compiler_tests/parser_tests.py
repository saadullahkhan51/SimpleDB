import unittest
from compiler.parser import Parser
from compiler.tokenizer import Tokenizer

class TestParser(unittest.TestCase):
    def setUp(self):
        
        self.parser = Parser()