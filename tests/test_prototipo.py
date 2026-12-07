import unittest
from src.prototipo import renderizar, json_script

class TestPrototipo(unittest.TestCase):
    def test_escapa_script(self):
        s=json_script({"nome":"</script><script>alert(1)</script>"})
        self.assertNotIn("<",s)
        self.assertIn("\\u003c",s)

    def test_renderiza_marcadores(self):
        s=renderizar("/* CSS */ /* JS */ /* DADOS */ /* TEMPORAL */","a{}","let a=1;",{"n":1},{"n":2})
        self.assertEqual(s,'a{} let a=1; {"n":1} {"n":2}')
