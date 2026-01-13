from py3pin.Pinterest import Pinterest as Pin
from config import PINTEREST_EMAIL, PINTEREST_PASSWORD, PINTEREST_USERNAME, PINTEREST_BOARD_ID


class Pinterest:
    def __init__(self, email=None, password=None, username=None, cred_root='data'):
        self.email = email or PINTEREST_EMAIL
        self.password = password or PINTEREST_PASSWORD
        self.username = username or PINTEREST_USERNAME
        self.cred_root = cred_root
        self.pinterest = None
        self._login()

    def _login(self):
        self.pinterest = Pin(
            email=self.email,
            password=self.password,
            username=self.username,
            cred_root=self.cred_root
        )
        self.pinterest.login()

    def get_board_ids(self):
        boards = self.pinterest.boards(username=self.username)
        return {board['name']: board['id'] for board in boards}

    def board_feed(self, board_id=None):
        board = board_id or PINTEREST_BOARD_ID
        return self.pinterest.board_feed(board_id=board)

    def upload(self, image_url, target_url, board_id=None, description="", title=""):
        board = board_id or PINTEREST_BOARD_ID
        self.pinterest.pin(
            board_id=board,
            image_url=image_url,
            description=description,
            title=title,
            link=target_url
        )

