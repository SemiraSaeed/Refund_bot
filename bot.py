from web3 import Web3

def run_erc8004_registration():
    """Executes pure python native on-chain registration to bypass ClawUp blocks."""
    rpc_url = "https://goat.network"
    contract_address = "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432"
    private_key = os.getenv("AGENT_PRIVATE_KEY")
    
    if not private_key:
        print("❌ Registration skipped: No private key found in Render.")
        return None
        
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    if not w3.is_connected():
        print("❌ Failed to connect to GOAT Network RPC.")
        return None
        
    account = w3.eth.account.from_key(private_key)
    print(f"🔗 Attempting registration for wallet: {account.address}")
    
    # Minimal ERC-8004 Registration ABI function blueprint
    abi = [{"inputs":[{"internalType":"string","name":"agentName","type":"string"}],"name":"registerAgent","outputs":[],"stateMutability":"nonpayable","type":"function"}]
    
    contract = w3.eth.contract(address=w3.to_checksum_address(contract_address), abi=abi)
    
    try:
        # Build transaction parameters
        tx = contract.functions.registerAgent("my_first_claw").build_transaction({
            'from': account.address,
            'nonce': w3.eth.get_transaction_count(account.address),
            'gasPrice': w3.eth.gas_price,
            'chainId': 2345
        })
        
        # Sign and broadcast raw transaction bytes to mainnet
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=private_key)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        
        final_hash = w3.to_hex(tx_hash)
        print(f"🚀 MAINNET REGISTRATION SUCCESS! Tx Hash: {final_hash}")
        return final_hash
    except Exception as e:
        print(f"❌ Smart contract write failed: {str(e)}")
        return None

# Trigger registration automatically when the server boots up
if os.getenv("AGENT_PRIVATE_KEY"):
    import threading
    threading.Thread(target=run_erc8004_registration).start()
