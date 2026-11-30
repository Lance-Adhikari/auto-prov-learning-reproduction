import json
from pathlib import Path
import tempfile
import unittest
from real_data_reproduction.scripts.inspect_theia import inspect_file, record_type


def record(kind):
    return {"datum": {"com.bbn.tc.schema.avro.cdm18." + kind: {}},
            "CDMVersion": "18", "source": "SOURCE_LINUX_THEIA"}


class TheiaTests(unittest.TestCase):
    def inspect(self, text, **options):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.json"
            path.write_text(text, encoding="utf-8")
            return inspect_file(path, **options)

    def test_limit_does_not_parse_next_line(self):
        result = self.inspect(json.dumps(record("Host")) + "\nnot json", limit=1)
        self.assertEqual(result["record_type_counts"], {"Host": 1})
        self.assertEqual(result["records_scanned"], 1)

    def test_counts_and_preview(self):
        text = "\n".join(json.dumps(record(k)) for k in ["Host", "Event", "Event"])
        result = self.inspect(text, limit=20, preview=1)
        self.assertEqual(result["record_type_counts"], {"Event": 2, "Host": 1})
        self.assertEqual(len(result["first_records"]), 1)
        self.assertEqual(result["cdm_versions"], {"18": 3})

    def test_empty_file(self):
        self.assertEqual(self.inspect("")["records_scanned"], 0)

    def test_malformed_line_reports_location(self):
        with self.assertRaisesRegex(ValueError, "line 2"):
            self.inspect(json.dumps(record("Host")) + "\ninvalid")

    def test_invalid_structure(self):
        for value in [[], {}, {"datum": {}}, {"datum": {"x": {}, "y": {}}},
                      {"datum": {"unknown": {}}}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                record_type(value)

    def test_invalid_limits(self):
        for options in [{"limit": 0}, {"limit": -1}, {"preview": -1}]:
            with self.assertRaises(ValueError):
                self.inspect("", **options)

    def test_bom_and_no_preview(self):
        result = self.inspect("\ufeff" + json.dumps(record("Subject")), preview=0)
        self.assertEqual(result["record_type_counts"], {"Subject": 1})
        self.assertEqual(result["first_records"], [])


if __name__ == "__main__":
    unittest.main()
