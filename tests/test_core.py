import unittest
from synthetic_domain_order_delta import run
fixture = {'baseline': ['low', 'med', 'high'], 'generated': ['high', 'low', 'unrated']}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'missing': ['med'], 'extra': ['unrated'], 'inversion_count': 1})
    
    def test_inserting_category_does_not_change_common_order(self):
        self.assertEqual(run({"baseline":["a","b"],"generated":["a","z","b"]})["inversion_count"],0)
