import unittest
from unittest.mock import MagicMock, patch
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.pinterest import Pinterest


class TestPinterest(unittest.TestCase):
    
    @patch('models.pinterest.Pinterest._login')
    def test_init_default_params(self, mock_login):
        pinterest = Pinterest()
        
        self.assertEqual(pinterest.email, '')
        self.assertEqual(pinterest.password, '')
        self.assertEqual(pinterest.username, '')
        self.assertEqual(pinterest.cred_root, 'data')
        mock_login.assert_called_once()

    @patch('models.pinterest.Pinterest._login')
    def test_init_custom_params(self, mock_login):
        pinterest = Pinterest(
            email='test@test.com',
            password='pass123',
            username='testuser',
            cred_root='custom_data'
        )
        
        self.assertEqual(pinterest.email, 'test@test.com')
        self.assertEqual(pinterest.password, 'pass123')
        self.assertEqual(pinterest.username, 'testuser')
        self.assertEqual(pinterest.cred_root, 'custom_data')
        mock_login.assert_called_once()

    @patch('models.pinterest.Pin')
    def test_login(self, mock_pin_class):
        mock_pin = MagicMock()
        mock_pin_class.return_value = mock_pin
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.email = 'test@test.com'
        pinterest.password = 'pass123'
        pinterest.username = 'testuser'
        pinterest.cred_root = 'data'
        pinterest._login()
        
        mock_pin_class.assert_called_once_with(
            email='test@test.com',
            password='pass123',
            username='testuser',
            cred_root='data'
        )
        mock_pin.login.assert_called_once()
        self.assertEqual(pinterest.pinterest, mock_pin)

    @patch('models.pinterest.Pinterest._login')
    def test_get_board_ids(self, mock_login):
        mock_pinterest = MagicMock()
        mock_pinterest.boards.return_value = [
            {'name': 'board1', 'id': 'id1'},
            {'name': 'board2', 'id': 'id2'}
        ]
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.pinterest = mock_pinterest
        pinterest.username = 'testuser'
        
        result = pinterest.get_board_ids()
        
        expected = {'board1': 'id1', 'board2': 'id2'}
        self.assertEqual(result, expected)
        mock_pinterest.boards.assert_called_once_with(username='testuser')

    @patch('models.pinterest.Pinterest._login')
    def test_board_feed_default(self, mock_login):
        mock_pinterest = MagicMock()
        mock_pinterest.board_feed.return_value = ['pin1', 'pin2']
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.pinterest = mock_pinterest
        
        result = pinterest.board_feed()
        
        self.assertEqual(result, ['pin1', 'pin2'])
        mock_pinterest.board_feed.assert_called_once()

    @patch('models.pinterest.Pinterest._login')
    @patch('models.pinterest.PINTEREST_BOARD_ID', 'test_board_id')
    def test_board_feed_custom(self, mock_login):
        mock_pinterest = MagicMock()
        mock_pinterest.board_feed.return_value = ['pin1', 'pin2']
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.pinterest = mock_pinterest
        
        result = pinterest.board_feed(board_id='custom_id')
        
        self.assertEqual(result, ['pin1', 'pin2'])
        mock_pinterest.board_feed.assert_called_once_with(board_id='custom_id')

    @patch('models.pinterest.Pinterest._login')
    def test_upload_default(self, mock_login):
        mock_pinterest = MagicMock()
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.pinterest = mock_pinterest
        
        pinterest.upload('img_url', 'target_url')
        
        mock_pinterest.pin.assert_called_once_with(
            board_id='',
            image_url='img_url',
            description='',
            title='',
            link='target_url'
        )

    @patch('models.pinterest.Pinterest._login')
    @patch('models.pinterest.PINTEREST_BOARD_ID', 'test_board_id')
    def test_upload_custom(self, mock_login):
        mock_pinterest = MagicMock()
        
        pinterest = Pinterest.__new__(Pinterest)
        pinterest.pinterest = mock_pinterest
        
        pinterest.upload(
            'img_url', 'target_url', 
            board_id='custom_id',
            description='Test desc',
            title='Test title'
        )
        
        mock_pinterest.pin.assert_called_once_with(
            board_id='custom_id',
            image_url='img_url',
            description='Test desc',
            title='Test title',
            link='target_url'
        )


if __name__ == '__main__':
    unittest.main()
