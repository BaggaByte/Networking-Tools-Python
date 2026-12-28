import unittest
from subnet_analyzer import ip_to_binary, describe


class SubnetTests(unittest.TestCase):
    def test_binary(self):
        self.assertEqual(ip_to_binary("192.0.2.1"), "11000000.00000000.00000010.00000001")

    def test_boundaries(self):
        self.assertEqual(describe("192.0.2.1", 0)["network"], "0.0.0.0/0")
        self.assertEqual(describe("192.0.2.1", 32)["host_bits"], 0)
        self.assertEqual(describe("192.0.2.1", 24)["network"], "192.0.2.0/24")

    def test_invalid(self):
        for ip, prefix in [("256.0.0.1", 24), ("1.2", 0), ("::1", 0),
                           ("192.0.2.1", -1), ("192.0.2.1", 33)]:
            with self.assertRaises(ValueError):
                describe(ip, prefix)
