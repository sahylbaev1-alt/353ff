from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://kaspi.kz/mc/")
print("Залогинься и настрой фильтр по артикулу в открывшемся браузере.")
print("Когда таблица с заказами появится на экране, нажми Enter здесь.")
input()

time.sleep(2)

all_order_ids = []
page_number = 1

while True:
    print(f"Обрабатываю страницу {page_number}...")

    all_links = driver.find_elements(By.TAG_NAME, "a")
    for link in all_links:
        href = link.get_attribute("href")
        if href and "/orders/" in href:
            order_id = href.split("/orders/")[-1].split("?")[0]
            if order_id not in all_order_ids:
                all_order_ids.append(order_id)

    print(f"Всего собрано заказов: {len(all_order_ids)}")

    try:
        next_button = driver.find_element(By.CLASS_NAME, "pagination-next")

        if next_button.get_attribute("disabled"):
            print("Кнопка 'следующая' отключена — это последняя страница.")
            break

        next_button.click()
        time.sleep(2)
        page_number += 1

    except Exception as e:
        print("Кнопка 'следующая страница' не найдена:", e)
        break

    if page_number > 500:
        break

print("\nВсего собрано заказов:", len(all_order_ids))
print(all_order_ids)

driver.quit()
