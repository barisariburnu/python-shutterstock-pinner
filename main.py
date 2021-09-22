import time
import config
import random
from models.pinterest import Pinterest
from models.shutterstock import Shutterstock


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pinterest = Pinterest()
    pins_in_board = pinterest.board_feed()
    src_of_pinned_images = {item["link"] for item in pins_in_board if "link" in item.keys()}

    for page_num in range(1, 100):
        shutterstock = Shutterstock(page_num=page_num)
        urls = shutterstock.get_all_images_from_page()

        for i in range(len(urls)):
            url = f"{config.SHUTTER_STOCK_URL}{urls[i]['href']}"
            img = shutterstock.get_image_from_detail_page(url)
            print(f"i:{i}; {url}")

            if url not in src_of_pinned_images:
                sleep_time = 1 * (36 + random.randint(3, 6))
                pinned = False

                while not pinned:
                    try:
                        pinterest.upload(img["src"], url, img["alt"])
                        pinned = True
                    except Exception as ex:
                        print(f"Exception as trying to pin. Exception: {ex}")
                        sleep_time *= 3
                        time.sleep(sleep_time)
                    finally:
                        sleep_time = 1 * (36 + random.randint(3, 6))

                print(f"Image was pinned. Source: {url}")
                time.sleep(sleep_time)
            else:
                print(f"Image is already pinned. Source: {url}")

    print('Here comes the end')
