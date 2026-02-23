import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="My Free Shop", page_icon="🛍️", layout="wide")

# 2. Hero Section
st.title("🚀 Featured Product Deals")
st.markdown("Welcome to my curated shop! Get the best products delivered to your door.")

# 3. Product Data (Simulated)
products = [
    {"name": "Ultra Watch", "price": "$199", "img": "https://via.placeholder.com/300", "link": "https://your-link.com"},
    {"name": "Wireless Buds", "price": "$89", "img": "https://via.placeholder.com/300", "link": "https://your-link.com"},
    {"name": "Smart Speaker", "price": "$45", "img": "https://via.placeholder.com/300", "link": "https://your-link.com"},
]

# 4. Product Display Grid
cols = st.columns(3)
for i, product in enumerate(products):
    with cols[i % 3]:
        st.image(product["img"], use_container_width=True)
        st.subheader(product["name"])
        st.write(f"**Price:** {product['price']}")
        st.link_button("Buy Now", url=product["link"])

# 5. Footer / SEO Text
st.divider()
st.markdown("### Why Shop With Us?")
st.write("We offer high-quality products with free shipping worldwide.")