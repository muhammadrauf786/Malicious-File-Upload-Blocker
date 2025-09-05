import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from upload_blocker import scan_file

class TestUploadBlocker(unittest.TestCase):
    def test_scan_file(self):
        # 1. Obfuscated file
        bad_file = {
            "filename": "cute_cat.png",
            "reported_mime": "image/png",
            "magic_mime": "application/x-httpd-php"
        }
        findings = scan_file(bad_file)
        self.assertEqual(len(findings), 2) # Spoofing + Content mismatch
        
        # 2. Dangerous Extension
        rce_file = {
            "filename": "shell.php",
            "reported_mime": "application/x-httpd-php",
            "magic_mime": "application/x-httpd-php"
        }
        findings2 = scan_file(rce_file)
        self.assertEqual(len(findings2), 1)
        self.assertIn("Dangerous extension", findings2[0])

        # 3. Good file
        good_file = {
            "filename": "profile.jpg",
            "reported_mime": "image/jpeg",
            "magic_mime": "image/jpeg"
        }
        findings3 = scan_file(good_file)
        self.assertEqual(len(findings3), 0)

if __name__ == '__main__':
    unittest.main()
