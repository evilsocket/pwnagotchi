import unittest

from pwnagotchi.utils import is_whitelisted, remove_whitelisted


class TestIsWhitelisted(unittest.TestCase):
    MAC = 'aa:bb:cc:dd:ee:0a'

    def test_mac_is_case_insensitive(self):
        self.assertTrue(is_whitelisted('Home', self.MAC, [self.MAC.upper()]))
        self.assertTrue(is_whitelisted('Home', self.MAC.upper(), [self.MAC]))

    def test_vendor_prefix_is_case_insensitive(self):
        self.assertTrue(is_whitelisted('Home', self.MAC, ['AA:BB:CC']))

    def test_essid_is_case_sensitive(self):
        self.assertTrue(is_whitelisted('Home', self.MAC, ['Home']))
        self.assertFalse(is_whitelisted('Home', self.MAC, ['home']))

    def test_not_whitelisted(self):
        self.assertFalse(is_whitelisted('Home', self.MAC, []))
        self.assertFalse(is_whitelisted('Home', self.MAC, ['Other', '11:22:33:44:55:66']))


class TestRemoveWhitelisted(unittest.TestCase):
    def test_mac_with_any_last_digit(self):
        for digit in '0123456789abcdef':
            with self.subTest(digit=digit):
                path = '/root/handshakes/Home_aabbccddee0%s.pcap' % digit
                self.assertEqual(remove_whitelisted([path], ['AA:BB:CC:DD:EE:0%s' % digit]), [])

    def test_essid_and_other_extensions(self):
        paths = ['/root/handshakes/Home_aabbccddee0a.pcap', '/root/handshakes/Home_aabbccddee0a.gps.json']
        self.assertEqual(remove_whitelisted(paths, ['Home']), [])

    def test_keeps_not_whitelisted(self):
        paths = ['/root/handshakes/Other_112233445566.pcap']
        self.assertEqual(remove_whitelisted(paths, ['Home', 'aa:bb:cc:dd:ee:0a']), paths)


if __name__ == '__main__':
    unittest.main()
