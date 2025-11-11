from appium import webdriver
from typing import Any, Dict
from appium.options.common import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

cap: Dict[str,Any] = {
    "platformName": "Android",

    "automationName": "UiAutomator2",
    "deviceName": "Android",
    "appPackage": "com.webkul.bagisto.mobikul",
    "appActivity": "webkul.bagisto_app_demo.MainActivity", #using this command to check the appPackage and AppActivity(to open the app and run this command "adb shell dumpsys window | find "mCurrentFocus"")
    "language": "en",
    "locale" : "US",
    "ignoreHiddenApiPolicyError": True,
    "noReset": True,
    "fullReset": False,
}

url = 'http://localhost:4723'
driver = webdriver.Remote(url, options=AppiumOptions().load_capabilities(cap))

# Wait up to 10 seconds for the Battery element to appear
wait = WebDriverWait(driver, 10)
el = wait.until(EC.presence_of_element_located(
    (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Bagisto Laravel App")')
))
el.click()

driver.quit()
