import requests

# Configuración
TOKEN_URL = 'http://127.0.0.1:8000/o/token/'
API_URL = 'http://127.0.0.1:8000/api/libros/'

CLIENT_ID = 'maX2jktWcLEnl9F1sFKMNX30QOQF3Jjd0Uid2wyw'
CLIENT_SECRET = 'T6lhLXYOb1iMbBcs1SHZeDOvRNhrDy0JSW8qgjaVGK33mHUoCtnFaGZP01hrLNLmqfp0yJAuIkzjKd3IGgwqjSV5E3kbKu0U52xc4i4z8bZQJDip94cZYbf7cwYzT55h'
USERNAME = 'admin2'
PASSWORD = '123'

print("=== Obteniendo Token OAuth 2.0 ===")

# Obtener token
response = requests.post(TOKEN_URL, data={
    'grant_type': 'password',
    'username': USERNAME,
    'password': PASSWORD,
    'client_id': CLIENT_ID,
    'client_secret': CLIENT_SECRET,
    'scope': 'read write'
})

if response.status_code == 200:
    token_data = response.json()
    access_token = token_data['access_token']
    
    print(f"✅ Token obtenido: {access_token[:50]}...")
    
    # Usar token para acceder a API
    headers = {'Authorization': f'Bearer {access_token}'}
    api_response = requests.get(API_URL, headers=headers)
    
    print(f"Status Code: {api_response.status_code}")
    print(f"Data: {api_response.json()}")
else:
    print(f"❌ Error: {response.status_code}")
    print(response.json())