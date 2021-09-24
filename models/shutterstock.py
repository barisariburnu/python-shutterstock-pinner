import random
import requests
from bs4 import BeautifulSoup
from config import SHUTTER_STOCK_URL, SHUTTER_STOCK_USERNAME, SHUTTER_SORT_BY
from models.user_agents import USER_AGENTS


class Shutterstock:
    def __init__(self, page_num):
        self.page = page_num
        self.user_agent = random.choice(USER_AGENTS)

    def get_all_images_from_page(self):
        url = f"{SHUTTER_STOCK_URL}/en/g/{SHUTTER_STOCK_USERNAME}?sort={SHUTTER_SORT_BY}&page={self.page}"
        page = requests.get(url, headers={"User-Agent": self.user_agent})
        soup = BeautifulSoup(page.content, "html.parser")
        urls = soup.find_all('a', href=True, class_="z_h_81637")
        return urls

    def get_image_from_detail_page(self, url):
        page = requests.get(url, headers={"User-Agent": self.user_agent})
        soup = BeautifulSoup(page.content, "html.parser")
        img = soup.find_all("img", class_="m_t_c4504")[0]['src']
        return img
