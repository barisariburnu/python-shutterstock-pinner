import time
import config
import pickledb
from datetime import datetime
from models.pinterest import Pinterest
from models.shutterstock import Shutterstock


def parse_image_url(url):
    parts = url.split('/')[-2:]
    key = parts[1]
    value = parts[0]
    return key, value


def construct_image_url(key, value):
    name = '-'.join(key.split('-')[:-1])
    _id = key.split('-')[-1:][0]
    return f'{config.SHUTTERSTOCK_IMAGE_URL}/{value}/{name}-600w-{_id}.jpg'


def pin_image(pinterest, db, image_url, source_url, key, value, max_retries=3):
    retry_count = 0
    while retry_count < max_retries:
        try:
            pinterest.upload(image_url, source_url)
            db.set(key, value)
            return True
        except Exception as ex:
            retry_count += 1
            print(f"Retry {retry_count}/{max_retries}: Exception while trying to pin. Exception: {ex}")
            time.sleep(config.RETRY_DELAY)
    return False


def main():
    pinterest = Pinterest()
    db = pickledb.load(f'database/board_{config.PINTEREST_BOARD_ID}.db', True)

    for page_num in range(1, config.MAX_PAGES + 1):
        shutterstock = Shutterstock(page_num=page_num)
        urls = shutterstock.get_all_images_from_page()

        for i, url_data in enumerate(urls):
            url = f"{config.SHUTTERSTOCK_URL}{url_data['href']}"
            print(f"Page: {page_num}; Image: {i}; URL: {url}")

            key, value = parse_image_url(url)

            if not db.get(key):
                image_url = construct_image_url(key, value)
                success = pin_image(pinterest, db, image_url, url, key, value)

                if success:
                    timestamp = datetime.now().strftime('%m/%d/%Y, %H:%M:%S')
                    print(f"Image was pinned at {timestamp}")
                    time.sleep(config.SLEEP_TIME)
                else:
                    print(f"Failed to pin image after {config.MAX_RETRIES} retries: {url}")
            else:
                print(f"Image is already pinned. Source: {url}")

    print('Processing complete')


if __name__ == '__main__':
    main()
