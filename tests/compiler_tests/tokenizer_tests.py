import unittest
from compiler.tokenizer import Tokenizer, TokenType, Token

class TestTokenizer(unittest.TestCase):
    
    def test_empty_input(self):
        sql = ""
        tokens = Tokenizer.tokenize(sql)
        self.assertEqual(tokens, [])
    
    def test_simple_select(self):
        sql = "SELECT * FROM users"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "SELECT"),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.KEYWORD, "FROM"),
            Token(TokenType.IDENTIFIER, "users")
        ]
        self.assertEqual(tokens, expected)

    def test_create_table(self):
        sql = "CREATE TABLE users ( id NUMBER )"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "CREATE"),
            Token(TokenType.KEYWORD, "TABLE"),
            Token(TokenType.IDENTIFIER, "users"),
            Token(TokenType.SYMBOL, "("),
            Token(TokenType.IDENTIFIER, "id"),
            Token(TokenType.IDENTIFIER, "NUMBER"),
            Token(TokenType.SYMBOL, ")")
        ]
        self.assertEqual(tokens, expected)

    def test_where_clause(self):
        sql = "SELECT id FROM users WHERE age = 25"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "SELECT"),
            Token(TokenType.IDENTIFIER, "id"),
            Token(TokenType.KEYWORD, "FROM"),
            Token(TokenType.IDENTIFIER, "users"),
            Token(TokenType.KEYWORD, "WHERE"),
            Token(TokenType.IDENTIFIER, "age"),
            Token(TokenType.OPERATOR, "="),
            Token(TokenType.NUMBER, "25")
        ]
        self.assertEqual(tokens, expected)

    def test_string_literals(self):
        sql = "SELECT * FROM users WHERE name = 'john'"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "SELECT"),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.KEYWORD, "FROM"),
            Token(TokenType.IDENTIFIER, "users"),
            Token(TokenType.KEYWORD, "WHERE"),
            Token(TokenType.IDENTIFIER, "name"),
            Token(TokenType.OPERATOR, "="),
            Token(TokenType.STRING, "'john'")
        ]
        self.assertEqual(tokens, expected)

    def test_multiple_symbols(self):
        sql = "SELECT id, name FROM users;"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "SELECT"),
            Token(TokenType.IDENTIFIER, "id"),
            Token(TokenType.SYMBOL, ","),
            Token(TokenType.IDENTIFIER, "name"),
            Token(TokenType.KEYWORD, "FROM"),
            Token(TokenType.IDENTIFIER, "users"),
            Token(TokenType.SYMBOL, ";")
        ]
        self.assertEqual(tokens, expected)

    def test_case_insensitive_keywords(self):
        sql = "select * from USERS where ID = 1"
        tokens = Tokenizer.tokenize(sql)
        expected = [
            Token(TokenType.KEYWORD, "select"),
            Token(TokenType.OPERATOR, "*"),
            Token(TokenType.KEYWORD, "from"),
            Token(TokenType.IDENTIFIER, "USERS"),
            Token(TokenType.KEYWORD, "where"),
            Token(TokenType.IDENTIFIER, "ID"),
            Token(TokenType.OPERATOR, "="),
            Token(TokenType.NUMBER, "1")
        ]
        self.assertEqual(tokens, expected)

if __name__ == '__main__':
    unittest.main()