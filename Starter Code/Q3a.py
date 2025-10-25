from sys import exit
from bitcoin.core.script import *
from bitcoin.wallet import CBitcoinSecret

from lib.utils import *
from lib.config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)
from Q1 import send_from_P2PKH_transaction


cust1_private_key = CBitcoinSecret(
    'cVLGLE9L1BFa2fJeZDfNG99rSFvEtPmxZuyP7jgdbgFQJe5FAash')
cust1_public_key = cust1_private_key.pub
cust2_private_key = CBitcoinSecret(
    'cSA2pYnYhAapdeqNSh5FnwWkYS8wiocrQF7BT8RN58t5CS1M8WPU')
cust2_public_key = cust2_private_key.pub
cust3_private_key = CBitcoinSecret(
    'cPojt5ikfwtGKcGRR9sSXgMf356GA1JDJABqzhuT8qvtNn91wUGH')
cust3_public_key = cust3_private_key.pub


######################################################################
# TODO: Complete the scriptPubKey implementation for Exercise 3

# You can assume the role of the bank for the purposes of this problem
# and use my_public_key and my_private_key in lieu of bank_public_key and
# bank_private_key.

Q3a_txout_scriptPubKey = [
        # Require bank signature first
        my_public_key, OP_CHECKSIGVERIFY,
        # Then require 1-of-3 customers
        OP_1, cust1_public_key, cust2_public_key, cust3_public_key, OP_3, OP_CHECKMULTISIG
]
######################################################################

if __name__ == '__main__':
    ######################################################################
    # Spend one of your remaining split UTXOs
    amount_to_send = 0.00024 # 24,000 sats
    txid_to_spend = (
        'cad0a53a202fdc3cba98264debac37f10638728d96f36abf5e310bc2dce53104')
    utxo_index = 2 # another split output
    ######################################################################

    response = send_from_P2PKH_transaction(amount_to_send, txid_to_spend, 
        utxo_index, Q3a_txout_scriptPubKey, my_private_key, network_type)
    print(response.status_code, response.reason)
    print(response.text)
