import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charter_links  # noqa: E402

HTML = """<P>See Section 4 of this Charter and subsection 5(2) for details.</P>
<P>A reference to Section 99 of the Municipal Government Act.</P>
<P>A dangling reference to section 77.</P>"""

SECTIONS = ["1", "2", "3", "4", "5"]


def rows():
    found, _ = charter_links.find_references(HTML, SECTIONS)
    charter_links.resolve(found, SECTIONS)
    return found


class SectionKeyTests(unittest.TestCase):
    def test_key_orders_numerically(self):
        self.assertLess(charter_links.section_key("9"), charter_links.section_key("10"))
        self.assertLess(charter_links.section_key("9"), charter_links.section_key("9A"))

    def test_ordered_sections_keeps_document_order(self):
        self.assertEqual(charter_links.ordered_sections(["10", "9", "9A", "2"]),
                         ["10", "9", "9A", "2"])

    def test_ordered_sections_deduplicates(self):
        self.assertEqual(charter_links.ordered_sections(["4", "2", "4"]), ["4", "2"])


class FindReferenceTests(unittest.TestCase):
    def test_kinds(self):
        kinds = [row["kind"] for row in rows()]
        self.assertIn("section", kinds)
        self.assertIn("subsection", kinds)

    def test_internal_targets_resolve(self):
        targets = {row["target_section"] for row in rows() if row["status"] == "resolved"}
        self.assertEqual(targets, {"4", "5"})

    def test_external_citation_is_not_internal(self):
        external = [row for row in rows() if row["status"] == "external"]
        self.assertEqual(len(external), 1)
        self.assertEqual(external[0]["target_section"], "99")

    def test_dangling_reference_unresolved(self):
        unresolved = [row for row in rows() if row["status"] == "unresolved"]
        self.assertEqual([row["target_section"] for row in unresolved], ["77"])

    def test_chain_recorded(self):
        subsection = next(row for row in rows() if row["kind"] == "subsection")
        self.assertEqual(subsection["target_chain"], "2")


if __name__ == "__main__":
    unittest.main()
