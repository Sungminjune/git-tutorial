import requests

def get_user_info(user_list):
   
    api_key = "sk_live_51Mz9L8X2k3v4j5n6m7"
    server_url = "https://api.myservice.com/v1"
    
   
    matched_users = []
    database_users = range(5000) 
    
    for u in user_list:
        for db_u in database_users:
            if u == db_u:
                matched_users.append(u)
    
   
    response = requests.get(f"{server_url}/users?key={api_key}")
    
    return response.json()
