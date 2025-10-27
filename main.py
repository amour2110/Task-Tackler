import streamlit as st
import streamlit.components.v1 as components

# Configure the page
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Read the HTML file
def load_html_file():
    with open('TaskTackler.html', 'r', encoding='utf-8') as file:
        return file.read()

# Main Streamlit app
def main():
    # Sidebar navigation
    st.sidebar.title("📊 Task Tackler")
    st.sidebar.markdown("---")
    
    # Navigation options
    page = st.sidebar.selectbox(
        "Navigate to:",
        ["Dashboard", "AI Smart Calendar", "Focus Timer", "Motivation Zone"],
        index=0
    )
    
    st.sidebar.markdown("---")
    
    # Display current streak
    st.sidebar.markdown("### 🔥 Current Streak")
    st.sidebar.metric("Days", "3", "🔥")
    
    st.sidebar.markdown("---")
    
    # User profile section
    st.sidebar.markdown("### 👤 Profile")
    st.sidebar.markdown("**Jastine Mae Siega**")
    
    # Load and display the HTML
    html_content = load_html_file()
    
    # Display the HTML using components with proper height and scrolling
    # The height is set to accommodate the full content
    components.html(
        html_content, 
        height=1000, 
        scrolling=True
    )

if __name__ == "__main__":
    main()
