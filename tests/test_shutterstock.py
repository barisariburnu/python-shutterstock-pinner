import unittest
from unittest.mock import MagicMock, patch
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.shutterstock import Shutterstock
import requests


class TestShutterstock(unittest.TestCase):
    
    def setUp(self):
        self.shutterstock = Shutterstock(page_num=1)

    def test_init(self):
        self.assertEqual(self.shutterstock.page, 1)
        self.assertIsNotNone(self.shutterstock.user_agent)
        self.assertEqual(self.shutterstock.sort_by, 'popular')

    def test_init_custom_params(self):
        custom = Shutterstock(page_num=2, username='testuser', sort_by='newest')
        self.assertEqual(custom.page, 2)
        self.assertEqual(custom.username, 'testuser')
        self.assertEqual(custom.sort_by, 'newest')

    @patch('models.shutterstock.SHUTTERSTOCK_URL', 'https://www.shutterstock.com')
    def test_build_url(self):
        url = self.shutterstock._build_url()
        expected = "https://www.shutterstock.com/en/g/?sort=popular&page=1"
        self.assertEqual(url, expected)

    @patch('models.shutterstock.requests.get')
    def test_fetch_page_success(self, mock_get):
        mock_response = MagicMock()
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.shutterstock._fetch_page("http://test.com")
        
        self.assertIsNotNone(result)
        mock_get.assert_called_once()

    @patch('models.shutterstock.requests.get')
    def test_fetch_page_failure(self, mock_get):
        mock_get.side_effect = requests.RequestException("Test error")
        
        result = self.shutterstock._fetch_page("http://test.com")
        
        self.assertIsNone(result)

    @patch('models.shutterstock.Shutterstock._fetch_page')
    @patch('models.shutterstock.BeautifulSoup')
    def test_get_all_images_from_page(self, mock_bs, mock_fetch):
        mock_response = MagicMock()
        mock_fetch.return_value = mock_response
        
        mock_soup = MagicMock()
        mock_soup.find_all.return_value = ['link1', 'link2']
        mock_bs.return_value = mock_soup
        
        result = self.shutterstock.get_all_images_from_page()
        
        self.assertEqual(result, ['link1', 'link2'])
        mock_bs.assert_called_once_with(mock_response.content, "html.parser")

    @patch('models.shutterstock.Shutterstock._fetch_page')
    def test_get_all_images_from_page_no_response(self, mock_fetch):
        mock_fetch.return_value = None
        
        result = self.shutterstock.get_all_images_from_page()
        
        self.assertEqual(result, [])


if __name__ == '__main__':
    unittest.main()
