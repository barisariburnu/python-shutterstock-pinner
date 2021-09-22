from py3pin.Pinterest import Pinterest as Pin
from config import PINTEREST_EMAIL, PINTEREST_PASSWORD, PINTEREST_USERNAME, BOARD_ID


class Pinterest:
    def __init__(self):
        self.pinterest = Pin(
            email=PINTEREST_EMAIL,
            password=PINTEREST_PASSWORD,
            username=PINTEREST_USERNAME,
            cred_root='data'
        )
        self.pinterest.login()

    def get_board_ids(self):
        dict_boards = {}
        boards = self.pinterest.boards(username=PINTEREST_USERNAME)

        for board in boards:
            dict_boards[board['name']] = board['id']

        return dict_boards

    def board_feed(self):
        return self.pinterest.board_feed(board_id=BOARD_ID)

    def upload(self, image_url, target_url, title):
        self.pinterest.pin(
            board_id=BOARD_ID,
            image_url=image_url,
            description=title,
            title=title,
            link=target_url
        )

