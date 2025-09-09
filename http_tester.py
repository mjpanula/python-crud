import requests
## tämän koodin avulla voi testata http-rest-rajapintoja

url = "http://localhost:8000/books/"

# Example POST
data = {"title": "Sample Book", "author": "Author Name", "description": "A sample book description."}
response = requests.post(url, json=data)
print("POST status:", response.status_code)
print("POST response:", response.json())

# Example PUT
response = requests.put("http://localhost:8000/books/1", json={"title": "Updated Book", "author": "Updated Author", "description": "An updated book description."})
print("PUT status:", response.status_code)
print("PUT response:", response.json())

# Example GET
response = requests.get("http://localhost:8000/books/", params={"query": "test"})
print("GET status:", response.status_code)
print("GET response:", response.json())
