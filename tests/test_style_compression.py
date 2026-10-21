import unittest

class TestStyleTableDeduplication(unittest.TestCase):
    def deduplicate_styles(self, rule_list):
        seen = set()
        unique = []
        for r in rule_list:
            if r not in seen:
                seen.add(r)
                unique.append(r)
        return unique

    def test_dedup_efficiency(self):
        rules = ['color: #fff', 'font-size: 16px', 'color: #fff', 'display: flex']
        result = self.deduplicate_styles(rules)
        self.assertEqual(len(result), 3)

if __name__ == '__main__':
    unittest.main()
