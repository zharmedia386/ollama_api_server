import requests
import json

# Test non-streaming mode
print("=== Non-streaming mode ===")
url = "http://127.0.0.1:8000/generate"
payload = {
    "prompt": "Tell me about Python",
    "is_streaming": False
}
headers = {"Content-Type": "application/json"}

response = requests.post(url, json=payload, headers=headers)
print(response.json())

print("\n=== Streaming mode ===")
# Test streaming mode
payload_streaming = {
    "prompt": "Tell me about Python",
    "is_streaming": True
}

response_streaming = requests.post(url, json=payload_streaming, headers=headers, stream=True)
for line in response_streaming.iter_lines():
    if line:
        line_str = line.decode('utf-8')
        if line_str.startswith('data: '):
            data = json.loads(line_str[6:])  # Remove 'data: ' prefix
            print(data['response'], end='', flush=True)
print()  # New line at the end