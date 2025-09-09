import requests

API_KEY = "ory_at_fUjxF5mjq4QTcQ2yM5t_ScXgtc0j36EXnrobV4ocV4k.12bISTWvd8JZEQO0IHMwmk4hfYJXpoUKMDgkXcm3TFU"

query = """
{
  ethereum {
    blocks(options: {limit: 1, desc: "height"}) {
      height
      timestamp {
        time
      }
    }
  }
}
"""

headers = {
    "X-API-KEY": API_KEY,
    "Content-Type": "application/json"
}

response = requests.post(
    "https://graphql.bitquery.io",
    json={"query": query},
    headers=headers
)

print("Status Code:", response.status_code)
print("Response Text:", response.text)
