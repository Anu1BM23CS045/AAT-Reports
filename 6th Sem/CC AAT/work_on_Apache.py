import requests
import random
import time

base_url = "http://localhost"

info_urls = [
    "/dashboard/",
    "/phpmyadmin/",
]

warn_urls = [
    "/",          # causes redirect to /dashboard/
]

error_urls = [
    "/random123",
    "/notfound.html",
    "/abcxyz"
]

for i in range(800):
    
    r = random.choice(["info","warn","error"])
    
    try:
        if r == "info":
            requests.get(base_url + random.choice(info_urls))
            
        elif r == "warn":
            requests.get(base_url + random.choice(warn_urls))
            
        elif r == "error":
            requests.get(base_url + random.choice(error_urls))
            
    except:
        pass

    time.sleep(5)

print("Logs generated!")