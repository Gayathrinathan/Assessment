import requests

ACCESS_TOKEN = "YOUR_ACCESS_TOKEN_HERE"
# create_user(ACCESS_TOKEN)

def create_user():


    url = "https://gorest.co.in/public/v2/users"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Auth {ACCESS_TOKEN}"
    }
    payload = {
        "name": "Gayathri",
        "gender": "female",
        "email": "gayathri123@gmail.com",
        "status": "active"
    }
    response = requests.post(url, json=payload, headers=headers)

    print("Create User Status:", response.status_code)
    print(response.json())
    return response.json()

def get_user(user_id):
    url = "https://gorest.co.in/public/v2/7440325"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Auth {ACCESS_TOKEN}"
    }
    query = {
        "query": f"query{{user(id: {user_id}) {{ id name email gender status }}}}"
    }
    response = requests.post(url, json=query, headers=headers)
    print("Get User (user_id) Status:", response.status_code)
    print(response.json())
    return response.json()

def update_user(user_id):
    url = f"https://gorest.co.in/public/v2/users/{user_id}"
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Auth {ACCESS_TOKEN}"
    }
    update_user(ACCESS_TOKEN, 7440325, "janvi", "Janvi.gopinath@gmail.com", "active")
    payload = {
        "name": "Janvi",
        "email": "Janvi.gopinath@gmail.com",
        "status": "active"
    }
    response = requests.patch(url, json=payload, headers=headers)
    print("Update User Status:", response.status_code)
    print(response.json())
    return response.json()

# Example test flow

created = create_user()
if created and "userid" in created:
    uid = created["userid"]
    get_user(uid)
    update_user(uid)
else:
    print("User creation failed and cannot run get/update tests.")