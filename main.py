import base64, getpass, json, traceback
import pyotp, sys
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from playwright.sync_api import sync_playwright

import warnings
warnings.filterwarnings("ignore", message=".*OTP secret.*")

import os
os.environ["PLAYWRIGHT_BROWSERS_PATH"] = "0"

BLOB = "" #enter here by creds.py
LOGIN_URL = "https://login.yu.ac.kr/sso/login.jsp?type=learningx"

def main():
    while(True):
        password = getpass.getpass("enter password: ")
        try:
            data = json.loads(Fernet(base64.urlsafe_b64encode(Scrypt(salt=base64.b64decode(BLOB)[:16], length=32, n=2**15, r=8, p=1).derive(password.encode()))).decrypt(base64.b64decode(BLOB)[16:]))
        except InvalidToken:
            if password == "exit":
                sys.exit(1)
            print("password incorrect")
            continue
        break

    print("running...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        page = browser.new_context(no_viewport=True).new_page()

        page.goto(LOGIN_URL)

        page.fill("#userId", data["id"])
        page.fill("#userPwd", data["pw"])
        page.click("#btn_login")
        
        page.wait_for_selector("input.xng2-authenticate-otp-input-text")
        page.fill("input.xng2-authenticate-otp-input-text", pyotp.TOTP(data["seed"]).now())
        page.click("button.xng2-authenticate-otp-input-button")

        page.wait_for_load_state("networkidle")

        page.locator(".xn-main-lms-link-wrap a").dispatch_event("click")

        while(True):
            txt = input('"exit" to exit > ')
            if txt == "exit":
                browser.close()
                sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback
        traceback.print_exc()
        input("enter to exit")