import requests
from datetime import datetime

# --- CONFIGURATION (REPLACE THESE PLACEHOLDERS WITH YOUR DETAILS) ---
TOKEN = "YOUR_PIXELA_TOKEN_HERE"
USERNAME = "YOUR_PIXELA_USERNAME_HERE"
GRAPH_ID = "YOUR_GRAPH_ID_HERE"
# --------------------------------------------------------------------

if TOKEN == "YOUR_PIXELA_TOKEN_HERE":
    print("Error: Please replace the TOKEN, USERNAME, and GRAPH_ID placeholders in main.py")
    exit(1)

pixela_endpoint = "https://pixe.la/v1/users"

# 1. Create User (Usually run once)
# user_params = {
#     "token": TOKEN,
#     "username": USERNAME,
#     "agreeTermsOfService": "yes",
#     "notMinor": "yes"
# }
# res = requests.post(url=pixela_endpoint, json=user_params)
# print(res.text)

# 2. Create Graph (Usually run once)
graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
graph_params = {
    "id": GRAPH_ID,
    "name": "Dev Growth",
    "unit": "hours",
    "type": "float",
    "color": "shibafu",
    "timezone": "Asia/Riyadh"
}
header = {
    "X-USER-TOKEN": TOKEN
}
# res = requests.post(url=graph_endpoint, json=graph_params, headers=header)
# print(res.text)

# 3. Post a pixel
pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
pixel_params = {
    "date": datetime.now().strftime("%Y%m%d"),
    "quantity": "2.5",
}

print(f"Posting pixel for date: {pixel_params['date']}")
res = requests.post(url=pixel_endpoint, json=pixel_params, headers=header)
print(res.text)
