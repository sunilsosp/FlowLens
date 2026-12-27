import unittest
from main import summarize
class TestFlow(unittest.TestCase):
    def test_totals(self):
        row={"src_ip":"192.0.2.1","dst_ip":"192.0.2.2","dst_port":"443","bytes":"100"}
        out=summarize([row,row,{"src_ip":"bad"}])
        self.assertEqual(out["total_bytes"],200)
        self.assertEqual(out["top_sources_by_bytes"],[("192.0.2.1",200)])
        self.assertEqual(out["invalid_rows"],1)
    def test_empty(self):
        self.assertEqual(summarize([])["total_bytes"],0)
