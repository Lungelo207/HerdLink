# =========================================================
# CONFIGURATION FILE FOR HERDLINK BREEDING
# =========================================================

# --- BLOCKCHAIN SETTINGS ---
RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"
CONTRACT_ADDRESS = "0x0b307cb3ed0F07951dB08DD5929e243dC0e39ab2"

CONTRACT_ABI = [
    {"inputs": [{"internalType": "uint256", "name": "_bullId", "type": "uint256"}], "name": "adminRefund", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "address", "name": "_user", "type": "address"}, {"internalType": "string", "name": "_newRole", "type": "string"}], "name": "adminUpdateUserRole", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "uint256", "name": "_bullId", "type": "uint256"}], "name": "confirmDelivery", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "uint256", "name": "_price", "type": "uint256"}, {"internalType": "string", "name": "_pedigree", "type": "string"}, {"internalType": "string", "name": "_bse", "type": "string"}], "name": "listBull", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "uint256", "name": "_bullId", "type": "uint256"}], "name": "pickUpBull", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "uint256", "name": "_bullId", "type": "uint256"}], "name": "purchaseBull", "outputs": [], "stateMutability": "payable", "type": "function"},
    {"inputs": [{"internalType": "string", "name": "_role", "type": "string"}], "name": "registerUser", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [{"internalType": "address", "name": "_newAdmin", "type": "address"}], "name": "transferOwnership", "outputs": [], "stateMutability": "nonpayable", "type": "function"},
    {"inputs": [], "name": "admin", "outputs": [{"internalType": "address", "name": "", "type": "address"}], "stateMutability": "view", "type": "function"},
    {"inputs": [], "name": "bullCount", "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}], "stateMutability": "view", "type": "function"},
    {"inputs": [{"internalType": "uint256", "name": "", "type": "uint256"}], "name": "bulls", "outputs": [{"internalType": "uint256", "name": "id", "type": "uint256"}, {"internalType": "address payable", "name": "seller", "type": "address"}, {"internalType": "address", "name": "buyer", "type": "address"}, {"internalType": "address", "name": "deliveryMan", "type": "address"}, {"internalType": "uint256", "name": "price", "type": "uint256"}, {"internalType": "string", "name": "pedigreeURI", "type": "string"}, {"internalType": "string", "name": "bseURI", "type": "string"}, {"internalType": "enum HerdLink.BullStatus", "name": "status", "type": "uint8"}], "stateMutability": "view", "type": "function"},
    {"inputs": [], "name": "getContractBalance", "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}], "stateMutability": "view", "type": "function"},
    {"inputs": [{"internalType": "address", "name": "", "type": "address"}], "name": "registry", "outputs": [{"internalType": "bool", "name": "isRegistered", "type": "bool"}, {"internalType": "string", "name": "role", "type": "string"}], "stateMutability": "view", "type": "function"}
]

# --- UI & APP SETTINGS ---
APP_NAME = "HerdLink Breeding"
APP_TAGLINE = "Secure Livestock Leasing on the Blockchain"

# CHANGED: Updated to .jpg and included the assets folder path
LOGO_PATH = "assets/logo.jpg"

# Dropdown options for User Registration
AVAILABLE_ROLES = ["Bull Owner", "Renter/Farmer", "Delivery Driver"]

# Maps the contract's integer status to readable text
BULL_STATUS_LABELS = {
    0: "Available",
    1: "Leased / Awaiting Pickup",
    2: "In Transit",
    3: "Delivered / Active"
}