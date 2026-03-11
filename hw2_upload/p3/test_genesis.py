import config
from p2p.interfaces.block import string_to_block
from blockchain import chaindb
from generate_example_pow_chain import genesis_block
import time
print(genesis_block.is_valid())
