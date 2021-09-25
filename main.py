import time
import config
import pickledb
from datetime import datetime
from models.pinterest import Pinterest
from models.shutterstock import Shutterstock


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pinterest = Pinterest()
    db = pickledb.load(f'database/board_{config.BOARD_ID}.db', False)

    for page_num in range(1, 100):
        shutterstock = Shutterstock(page_num=page_num)
        urls = shutterstock.get_all_images_from_page()

        for i in range(len(urls)):
            url = f"{config.SHUTTER_STOCK_URL}{urls[i]['href']}"
            img = shutterstock.get_image_from_detail_page(url)
            print(f"p:{page_num}; i:{i}; {url}")

            key = url.split('/')[-2:][1]
            value = url.split('/')[-2:][0]

            if not db.get(key):
                pinned = False

                while not pinned:
                    try:
                        pinterest.upload(img, url)
                        db.set(key, value)
                        pinned = True
                    except Exception as ex:
                        print(f"Exception as trying to pin. Exception: {ex}")
                        time.sleep(config.SLEEP_TIME)

                print(f"Image was pinned at {datetime.now().strftime('%m/%d/%Y, %H:%M:%S')}")
                time.sleep(config.SLEEP_TIME)
            else:
                print(f"Image is already pinned. Source: {url}")

        if db.dump():
            print('Database successfully updated')
        else:
            print('Error occurred while updating database')

    print('Here comes the end')
