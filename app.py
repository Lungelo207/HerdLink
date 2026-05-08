import os
import json
import streamlit as st
from web3 import Web3
from streamlit_js_eval import streamlit_js_eval
import config

# ==========================================
# SETUP & PATH FIX (IMPORTANT)
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# ==========================================
# SETUP & INITIALISATION
# ==========================================
w3 = Web3(Web3.HTTPProvider(config.RPC_URL))
contract = w3.eth.contract(address=config.CONTRACT_ADDRESS, abi=config.CONTRACT_ABI)

# ==========================================
# METAMASK CONNECTION LOGIC
# ==========================================
connected_address_raw = streamlit_js_eval(
    js_expressions="window.ethereum ? window.ethereum.selectedAddress : null",
    key="check_wallet"
)
wallet_address = w3.to_checksum_address(connected_address_raw) if connected_address_raw else None


def send_transaction(function_call, value_wei=0):
    if not wallet_address:
        st.error("⚠️ Blockchain Action Blocked: Please connect MetaMask.")
        return

    with st.spinner("Preparing transaction... Please confirm in MetaMask."):
        try:
            tx = function_call.build_transaction({
                'from': wallet_address,
                'value': value_wei,
                'nonce': w3.eth.get_transaction_count(wallet_address)
            })

            js_tx = {
                'to': tx['to'],
                'from': wallet_address,
                'data': tx['data'],
                'value': hex(value_wei)
            }

            js_code = f"""
            window.ethereum.request({{
                method: 'eth_sendTransaction',
                params: [{json.dumps(js_tx)}]
            }}).then(hash => hash).catch(err => 'ERROR:' + err.message)
            """

            tx_hash = streamlit_js_eval(js_expressions=js_code, key=f"tx_{tx['data'][:10]}")

            if tx_hash:
                if str(tx_hash).startswith("ERROR"):
                    st.error(f"Transaction failed: {tx_hash}")
                else:
                    st.success("Transaction submitted successfully!")
                    st.markdown(f"[View on Etherscan](https://sepolia.etherscan.io/tx/{tx_hash})")

        except Exception as e:
            st.error(f"Error building transaction: {str(e)}")


# ==========================================
# HELPER: RENDER LOCAL IMAGE (FIXED)
# ==========================================
def render_local_image(filename, caption_text):
    image_path = os.path.join(ASSETS_DIR, filename)

    if os.path.exists(image_path):
        st.image(image_path, caption=caption_text, use_container_width=True)
    else:
        st.warning(f"📸 Image Not Found: {image_path}")


# ==========================================
# UI COMPONENTS: LOGO & NAVIGATION (FIXED)
# ==========================================
logo_full_path = os.path.join(ASSETS_DIR, config.LOGO_PATH)

# fallback to png
if not os.path.exists(logo_full_path):
    fallback_png = os.path.join(ASSETS_DIR, "logo.png")
    if os.path.exists(fallback_png):
        logo_full_path = fallback_png

# display logo
if os.path.exists(logo_full_path):
    st.sidebar.image(logo_full_path, use_container_width=True)
else:
    st.sidebar.error(f"❌ Logo not found at: {logo_full_path}")

# sidebar nav
st.sidebar.title("Leasing Menu")
page = st.sidebar.radio("Go to:", [
    "About Us",
    "Market Dashboard",
    "User Profile",
    "Leasing Market",
    "Logistics & Delivery",
    "System Administrator",
    "Submit a Review"
])

st.sidebar.divider()

if wallet_address:
    st.sidebar.success(f"Connected: {wallet_address[:6]}...{wallet_address[-4:]}")
else:
    st.sidebar.warning("Wallet disconnected")
    if st.sidebar.button("Connect MetaMask"):
        streamlit_js_eval(
            js_expressions="window.ethereum.request({ method: 'eth_requestAccounts' })",
            key="connect_btn"
        )
        st.rerun()

# ==========================================
# MAIN PAGE HEADER
# ==========================================
st.title(config.APP_NAME)
st.caption(config.APP_TAGLINE)
st.divider()

# ==========================================
# PAGE: ABOUT US
# ==========================================
if page == "About Us":
    st.header("About HerdLink Leasing")
    render_local_image("about_us.jpg", "Elite Breeding Bulls")

    st.subheader("🌾 Bridging Tradition with Technology")
    st.write("""
    At **HerdLink**, we recognize that the backbone of the livestock industry is built on trust and heritage.
    HerdLink was created to modernize the bull leasing exchange, ensuring that farmers can focus on genetics
    while our technology handles the financial security of the deal.
    """)

    st.divider()
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎯 Our Mission")
        st.write("To create a secure marketplace where bull owners and renters can transact with absolute confidence.")

    with col2:
        st.markdown("### 🔐 The Escrow Edge")
        st.write("Our Smart Contract holds lease funds safely. Funds are only released to the owner once the bull arrives safely.")

# ==========================================
# PAGE: MARKET DASHBOARD
# ==========================================
elif page == "Market Dashboard":
    st.header("Breeding Network Overview")
    render_local_image("dashboard.jpg", "Network Overview")

    try:
        total_bulls = contract.functions.bullCount().call()
        contract_balance_eth = w3.from_wei(contract.functions.getContractBalance().call(), 'ether')

        c1, c2 = st.columns(2)
        c1.metric("Bulls Currently Listed", total_bulls)
        c2.metric("Funds in Escrow (ETH)", f"{contract_balance_eth:.4f}")

    except:
        st.error("Connect to Sepolia to see live data.")

# ==========================================
# PAGE: USER PROFILE
# ==========================================
elif page == "User Profile":
    st.header("User Registration")

    user_is_reg = False

    if wallet_address:
        try:
            is_reg, role = contract.functions.registry(wallet_address).call()
            if is_reg:
                st.success(f"✅ Verified Account: **{role}**")
                user_is_reg = True
        except:
            pass

    if not user_is_reg:
        selected_role = st.selectbox("I am joining as a:", config.AVAILABLE_ROLES)

        st.divider()
        
        # --- Mandatory Document Upload Logic ---
        if selected_role in ["Bull Owner", "Renter/Farmer"]:
            st.info("ℹ️ **Ranch Details** are mandatory to verify your agricultural footprint.")
            uploaded_doc = st.file_uploader("Upload Ranch Details (PDF, JPG, PNG)", type=["pdf", "jpg", "jpeg", "png"])
            
        elif selected_role == "Delivery Driver":
            st.info("ℹ️ **Company Details** are mandatory to verify your transport licensing.")
            uploaded_doc = st.file_uploader("Upload Company Details (PDF, JPG, PNG)", type=["pdf", "jpg", "jpeg", "png"])
            
        else:
            # Fallback for any other roles in config
            uploaded_doc = st.file_uploader("Upload Mandatory Documents", type=["pdf", "jpg", "jpeg", "png"])

        # --- Registration Execution ---
        if st.button("Register Account"):
            if uploaded_doc is None:
                st.error("🚨 Registration Blocked: You must upload your mandatory documents to continue.")
            else:
                st.success("Document attached successfully! Preparing transaction...")
                
                # Note: The file is currently kept in Streamlit's memory. 
                # In a full-scale Web3 environment, you would push 'uploaded_doc' 
                # to decentralized storage (like IPFS/Pinata) here, and optionally 
                # send the resulting CID to your smart contract.
                
                send_transaction(contract.functions.registerUser(selected_role))

# ==========================================
# PAGE: LEASING MARKET
# ==========================================
elif page == "Leasing Market":
    st.header("Leasing Marketplace")

    mode = st.radio("I want to:", ["List Bull for Lease", "View Available Bulls"], horizontal=True)

    if mode == "List Bull for Lease":
        with st.form("list_form"):
            price = st.number_input("Lease Fee (ETH)", min_value=0.0001, format="%.4f")
            pedigree = st.text_input("Link to Pedigree Docs")
            bse = st.text_input("Link to Health Certs")

            if st.form_submit_button("Publish Listing"):
                send_transaction(contract.functions.listBull(w3.to_wei(price, 'ether'), pedigree, bse))

    else:
        try:
            total = contract.functions.bullCount().call()

            bid = st.number_input("Enter Bull ID:", min_value=1, max_value=total if total > 0 else 1)

            if st.button("View Details"):
                data = contract.functions.bulls(bid).call()

                st.write(f"**Status:** {config.BULL_STATUS_LABELS.get(data[7])}")
                st.write(f"**Fee:** {w3.from_wei(data[4], 'ether')} ETH")

                if data[7] == 0:
                    if st.button("Confirm Lease & Pay Escrow"):
                        send_transaction(contract.functions.purchaseBull(bid), value_wei=data[4])

        except:
            st.info("No listings found.")

# ==========================================
# PAGE: LOGISTICS
# ==========================================
elif page == "Logistics & Delivery":
    st.header("Logistics")
    render_local_image("truck.jpg", "Transport Management")

    c1, c2 = st.columns(2)

    with c1:
        id_p = st.number_input("Pickup ID:", min_value=1)
        if st.button("Confirm Pickup"):
            send_transaction(contract.functions.pickUpBull(id_p))

    with c2:
        id_d = st.number_input("Delivery ID:", min_value=1)
        if st.button("Confirm Arrival"):
            send_transaction(contract.functions.confirmDelivery(id_d))

# ==========================================
# PAGE: ADMIN & REVIEWS
# ==========================================
elif page == "System Administrator":
    st.header("Admin Control")

    rid = st.number_input("Refund ID:", min_value=1)

    if st.button("Force Refund"):
        send_transaction(contract.functions.adminRefund(rid))

elif page == "Submit a Review":
    st.header("Lease Feedback")
    render_local_image("review.jpg", "Review Section")

    with st.form("r"):
        st.select_slider("Rating", ["Poor", "Fair", "Average", "Good", "Excellent"])
        st.text_area("Experience Notes")

        if st.form_submit_button("Submit Review"):
            st.success("Thank you!")