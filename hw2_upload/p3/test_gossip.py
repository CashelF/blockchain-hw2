import subprocess
import time

node_proc = subprocess.Popen(["python", "run_node.py", "1"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
time.sleep(2)

gen_proc = subprocess.Popen(["python", "generate_example_pow_chain.py"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
time.sleep(10)

gen_proc.terminate()
time.sleep(1)
node_proc.terminate()

out, err = node_proc.communicate()
print("NODE STDOUT:\n", out.decode("utf-8"))
