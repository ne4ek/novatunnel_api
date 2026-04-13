import json
import base64

def generate_vmess_url(uuid, host, port, name):
    config = {
        "v": "2",
        "ps": name,
        "add": host,
        "port": str(port),
        "id": uuid,
        "aid": str(0),
        "net": "ws",
        "type": "none",
        "host": "",
        "path": "/websocket",
        "tls": "none"
    }
    
    vmess_link = "vmess://" + base64.b64encode(json.dumps(config).encode()).decode()
    return vmess_link
