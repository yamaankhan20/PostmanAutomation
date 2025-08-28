from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time


class PostmanAutomation:
    def __init__(self, chrome_driver_path, debugger_address="127.0.0.1:8989"):
        opt = Options()
        opt.add_experimental_option("debuggerAddress", debugger_address)
        service = Service(chrome_driver_path)
        self.driver = webdriver.Chrome(service=service, options=opt)

    def open_postman(self):
        self.driver.get("https://web.postman.co/")
        time.sleep(5)

    def login_check(self):
        if "login" in self.driver.current_url.lower():
            print("Not logged in. Please login manually once.")
            self.driver.quit()
            exit()
        print("Logged into Postman")

    def select_account(self):
        try:
            account_btn = self.driver.find_element(By.CSS_SELECTOR, "a.entity.pm-card-account")
            account_name = account_btn.text.strip()
            print("Selecting account:", account_name)
            account_btn.click()
            time.sleep(5)
        except:
            print("No account chooser found, continuing...")

    def select_workspace(self):
        try:
            workspaces = self.driver.find_elements(
                By.CSS_SELECTOR,
                ".RecentWorkspacesList__StyledList-postman-app__sc-ebi26h-0 ol > a"
            )
            print("Available Workspaces:")
            for idx, ws in enumerate(workspaces, 1):
                print(f"{idx}. {ws.text}")

            if workspaces:
                workspaces[0].click()
                print("Selected Workspace:", workspaces[0].text)
                time.sleep(5)
            else:
                print("No workspaces found")
        except Exception as e:
            print("Workspace selection failed:", e)

    def select_collection(self):
        try:
            collections = self.driver.find_elements(By.CSS_SELECTOR,
                                               '.collection-sidebar-list__list .collection-virtualized-list-item__head')
            print("Collections inside Workspace:")
            collection_dict = {}
            for idx, c in enumerate(collections, 1):
                print(f"{idx}. {c.text}")
                collection_dict[idx] = c

            if collections:
                # User input
                choice = int(input("\nEnter the number of the collection you want to open: "))
                if choice in collection_dict:
                    collection_dict[choice].click()
                    print("Selected Collection:", collection_dict[choice].text)
                    time.sleep(5)
                else:
                    print("Invalid choice")
            else:
                print("No collections found")
        except Exception as e:
            print("Could not detect collections:", e)


if __name__ == "__main__":
    bot = PostmanAutomation(chrome_driver_path=r"D:\me\scraper\drivers\chromedriver.exe")
    bot.open_postman()
    bot.login_check()
    bot.select_account()
    bot.select_workspace()
    bot.select_collection()
