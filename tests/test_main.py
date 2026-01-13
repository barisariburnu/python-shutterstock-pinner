import unittest
from unittest.mock import MagicMock, patch
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import main


class TestMain(unittest.TestCase):
    
    def test_parse_image_url(self):
        url = "https://www.shutterstock.com/image-photo/test-name-123456"
        key, value = main.parse_image_url(url)
        self.assertEqual(key, "test-name-123456")
        self.assertEqual(value, "image-photo")

    def test_construct_image_url(self):
        key = "test-name-123456"
        value = "image-photo"
        result = main.construct_image_url(key, value)
        expected = "https://image.shutterstock.com/image-photo/test-name-600w-123456.jpg"
        self.assertEqual(result, expected)

    @patch('main.time.sleep')
    @patch('main.datetime')
    def test_pin_image_success(self, mock_datetime, mock_sleep):
        mock_pinterest = MagicMock()
        mock_db = MagicMock()
        mock_pinterest.upload.return_value = None
        mock_db.set.return_value = True
        
        result = main.pin_image(
            mock_pinterest, mock_db, 
            "image_url", "source_url", "key", "value", 
            max_retries=2
        )
        
        self.assertTrue(result)
        mock_pinterest.upload.assert_called_once_with("image_url", "source_url")
        mock_db.set.assert_called_once_with("key", "value")

    @patch('main.time.sleep')
    def test_pin_image_failure(self, mock_sleep):
        mock_pinterest = MagicMock()
        mock_db = MagicMock()
        mock_pinterest.upload.side_effect = Exception("Test error")
        
        result = main.pin_image(
            mock_pinterest, mock_db, 
            "image_url", "source_url", "key", "value", 
            max_retries=2
        )
        
        self.assertFalse(result)
        self.assertEqual(mock_pinterest.upload.call_count, 2)


if __name__ == '__main__':
    unittest.main()
