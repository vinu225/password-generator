import streamlit as st
import secrets
import string

# --- Configuration ---
# Setting the title and layout of the Streamlit app
st.set_page_config(
    page_title="Secure Password Generator",
    layout="centered",
    initial_sidebar_state="collapsed"
)

def generate_secure_password(length, use_upper, use_numbers, use_symbols):
    """Generates a cryptographically secure password based on user selections."""
    
    # Base character set (lowercase is always included for minimum complexity)
    characters = string.ascii_lowercase
    
    if use_upper:
        characters += string.ascii_uppercase
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    
    # Check if any character type is selected (should always be true as lowercase is default)
    if not characters:
        return "" 

    # Generate password using secrets.choice() for security
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

# --- Streamlit App Layout ---

st.title("🔐 Secure Password Generator")
st.markdown("Use the options below to create a strong, random password.")

# --- Input Widgets ---

# Length Slider
length = st.slider(
    "Password Length", 
    min_value=6, 
    max_value=32, 
    value=12, 
    step=1,
    help="Select the desired length of your password."
)

st.write(f"*Selected Length:* {length} characters")

st.markdown("---")

# Complexity Checkboxes
st.subheader("Character Set Options")

col1, col2, col3 = st.columns(3)

with col1:
    use_upper = st.checkbox("Uppercase (ABC)", value=True)
with col2:
    use_numbers = st.checkbox("Numbers (123)", value=True)
with col3:
    use_symbols = st.checkbox("Symbols (!@#)", value=True)

st.markdown("---")

# --- Generation Logic ---

if st.button("Generate Password", type="primary"):
    if not (use_upper or use_numbers or use_symbols):
        st.error("Please select at least one character set (Uppercase, Numbers, or Symbols) in addition to the default lowercase letters.")
    else:
        # Call the generation function
        new_password = generate_secure_password(length, use_upper, use_numbers, use_symbols)
        
        # Store the generated password in the session state for display
        st.session_state['generated_password'] = new_password

# --- Output and Display ---

# Initialize session state if it doesn't exist to prevent errors on first run
if 'generated_password' not in st.session_state:
    st.session_state['generated_password'] = ""

current_password = st.session_state['generated_password']

if current_password:
    st.subheader("Your Generated Password:")
    
    # Display the password in a text area, making it easy to see and copy
    st.text_area(
        label="Password:",
        value=current_password,
        height=50,
        key="password_output",
        help="Copy this password and store it securely."
    )
    
    # Optional: Display a success message
    st.success("Password generated successfully! Copy it now.")
