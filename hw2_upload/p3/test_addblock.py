import requests
import json
from generate_example_pow_chain import genesis_block
print("Sending genesis block...")
r = requests.post("http://127.0.0.1:5001/p2pmessage/addblock/5000", data=str(genesis_block))
print(r.status_code)
