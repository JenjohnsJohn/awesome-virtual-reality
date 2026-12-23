import unittest,app
class Tests(unittest.TestCase):
    def test_turns(self):
        self.assertEqual(app.snap_turns(0,90),[30,30,30])
        self.assertEqual(app.snap_turns(10,340),[-30])
        with self.assertRaises(ValueError):app.snap_turns(0,45)
if __name__=="__main__":unittest.main()
