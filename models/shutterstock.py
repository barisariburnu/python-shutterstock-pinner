import random
import requests
from bs4 import BeautifulSoup
from config import SHUTTERSTOCK_URL, SHUTTERSTOCK_USERNAME, SHUTTERSTOCK_SORT_BY
from models.user_agents import USER_AGENTS


class Shutterstock:
    def __init__(self, page_num, username=None, sort_by=None):
        self.page = page_num
        self.username = username or SHUTTERSTOCK_USERNAME
        self.sort_by = sort_by or SHUTTERSTOCK_SORT_BY
        self.user_agent = random.choice(USER_AGENTS)

    def _build_url(self):
        return f"{SHUTTERSTOCK_URL}/en/g/{self.username}?sort={self.sort_by}&page={self.page}"

    def _fetch_page(self, url):
        try:
            response = requests.get(url, headers={"User-Agent": self.user_agent})
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            print(f"Error fetching page {url}: {e}")
            return None

    def get_all_images_from_page(self):
        url = self._build_url()
        response = self._fetch_page(url)
        
        if not response:
            return []

        soup = BeautifulSoup(response.content, "html.parser")
        urls = soup.find_all('a', href=True, class_="z_h_81637")
        return urls

