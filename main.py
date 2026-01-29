from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

#making the browser stay open
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

#expected network speeds
PROMISED_DOWN=150
PROMISED_UP=10
CHROME_DRIVER_PATH="/Users/angeLa/DeveLopment/chromedriver"
EMAIL=#YOUR TWITTER EMAIL
PWD=#YOUR TWITTER PASSWORD
USER=#YOUR TWITTER USERNAME
driver=webdriver.Chrome(options=chrome_options)

class InternetSpeedBot():
    def __init__(self):
        self.down=0
        self.up=0
    def get_internet_speed(self):
        #running speed test to collect data
        driver.get("https://www.speedtest.net")
        time.sleep(5)
        go=driver.find_element(By.XPATH,'//*[@id="container"]/div[1]/div[3]/div/div/div/div[2]/div[2]/div/div[2]/a/span[4]')
        go.click()
        time.sleep(40)
        self.down = driver.find_element(
            By.CSS_SELECTOR,
            ".result-data-large.number.result-data-value.download-speed"
        ).text
        self.up=driver.find_element(By.CSS_SELECTOR,".result-data-large.number.result-data-value.upload-speed").text
        print(self.down,self.up)
    def tweet_at_provider(self):

        #manual sign in into X.COM using username,email and password
        driver.get("https://x.com/home")
        time.sleep(8)
        sing_in=driver.find_element(By.NAME,"text")
        sing_in.click()
        sing_in.send_keys(EMAIL)
        sing_in.send_keys(Keys.ENTER)
        time.sleep(8)
        user=driver.find_element(By.NAME,"text")
        user.send_keys(USER)
        user.send_keys(Keys.ENTER)
        pwd=driver.find_element(By.NAME,"password")
        pwd.send_keys(PWD)
        pwd.send_keys(Keys.ENTER)
        time.sleep(5)

        #Finding the textbox and sending our message
        type=driver.find_element(By.CSS_SELECTOR,".public-DraftStyleDefault-block.public-DraftStyleDefault-ltr")
        type.click()
        MSG=f"Hey Internet Provider, why is my internet speed {self.down}down/{self.up}up when I pay for 150down/10up?"
        type.send_keys(MSG)
        time.sleep(2)

bot=InternetSpeedBot()
bot.get_internet_speed()
bot.tweet_at_provider()


