import unittest

from philon_desktop.documents import first_block_id, page_id_at, page_position, with_replaced_block

SELECTED_PAGES = {
    "pages": [{"id": "page-5", "number": 5}, {"id": "page-6", "number": 6}, {"id": "page-8", "number": 8}],
    "blocks": [{"id": "a", "page": "page-5"}, {"id": "b", "page": "page-8"}],
}


class PagePositionTest(unittest.TestCase):
    def test_a_page_selection_is_walked_by_position(self):
        self.assertEqual(page_position(SELECTED_PAGES, "page-8"), 2)
        self.assertEqual(page_id_at(SELECTED_PAGES, 1), "page-6")
        self.assertIsNone(page_id_at(SELECTED_PAGES, 3))
        self.assertIsNone(page_id_at(SELECTED_PAGES, -1))

    def test_a_page_without_blocks_selects_none(self):
        self.assertEqual(first_block_id(SELECTED_PAGES, "page-8"), "b")
        self.assertIsNone(first_block_id(SELECTED_PAGES, "page-6"))


class ReplacedBlockTest(unittest.TestCase):
    def test_a_late_repair_leaves_another_documents_block_alone(self):
        opened_since = {"results": [{"outputs": {"ir": "/b.json"}, "blocks": [{"id": "block-1", "text": "kept"}]}]}
        late = {"id": "block-1", "text": "from the other document"}
        self.assertEqual(with_replaced_block(opened_since, "/a.json", late), opened_since)
        self.assertEqual(with_replaced_block(opened_since, "/b.json", late)["results"][0]["blocks"], [late])


if __name__ == "__main__":
    unittest.main()
