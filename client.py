import requests 
# http/rest client for MCP server
# This client will connect to the MCP server and make a request


url = "http://localhost:8000/mcp/"

headers ={
    "Accept": "application/json, text/event-stream",
}

body={
    "jsonrpc": "2.0",
    "method": "tools/list",
    "params": {},
    "id": 1     

}

response = requests.post(url, json=body, headers=headers)
if response.status_code == 200:
    print("Response received successfully:")
for line in response.iter_lines():
    if line:
       print(line)
       

 