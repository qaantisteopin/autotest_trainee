import os
import requests
from dotenv import load_dotenv

load_dotenv()

class ClientUser:


    @staticmethod
    def post_new_user(body, headers):
        return requests.post(os.getenv("AUTOTEST_URL_USER"), json=body,headers=headers)

