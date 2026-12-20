import io, os, tempfile, unittest
from merge_csv_files import merge, write_csv

class TestMerge(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        def write(name, text):
            path = os.path.join(self.dir, name)
            with open(path, "w", encoding="utf-8") as f: f.write(text)
            return path
        self.jan = write("jan.csv", "name,score\nAna,90\nBudi,75\n")
        self.feb = write("feb.csv", "name,score,note\nAna,95,improved\n")
    def test_union_of_columns(self):
        columns, rows = merge([self.jan, self.feb])
        self.assertEqual(columns, ["name", "score", "note"])
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0].get("note", ""), "")
        self.assertEqual(rows[2]["note"], "improved")
    def test_add_source_and_output(self):
        columns, rows = merge([self.jan, self.feb], add_source=True)
        out = io.StringIO(); write_csv(columns, rows, out)
        text = out.getvalue()
        self.assertIn("name,score,note,source_file", text)
        self.assertIn("Ana,90,,jan.csv", text)
        self.assertIn("Ana,95,improved,feb.csv", text)

if __name__ == "__main__":
    unittest.main()
