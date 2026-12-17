import pathlib, tempfile, unittest
from markdown_local_link_checker import broken_links
class T(unittest.TestCase):
    def test_missing_and_ok(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d); (root/"ok.md").write_text("hi")
            (root/"a.md").write_text("[ok](ok.md) [bad](nope.md) [web](https://example.com)")
            self.assertEqual(broken_links(root/"a.md"),["nope.md"])
if __name__=="__main__": unittest.main()
