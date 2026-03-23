import streamlit as st
import pandas as pd

# Simple sentiment function
def get_sentiment(review):
    review = review.lower()

    positive_words = ["good", "amazing", "best", "excellent", "nice", "tasty", "fast"]
    negative_words = ["bad", "worst", "slow", "poor"]

    for word in positive_words:
        if word in review:
            return "Positive"

    for word in negative_words:
        if word in review:
            return "Negative"

    return "Neutral"

# Function to calculate positive %
def analyze_file(file):
    data = pd.read_csv(file)
    data["Sentiment"] = data["review"].apply(get_sentiment)

    total = len(data)
    positive = len(data[data["Sentiment"] == "Positive"])

    return round((positive / total) * 100, 2)

# UI
st.title("🧠 Smart Decision App")

user_input = st.text_input("Enter product or food:")

if st.button("Analyze"):

    if user_input.lower() in ["shoe", "mobile", "laptop"]:
        st.subheader("🛒 Product Analysis")

        amazon_score = analyze_file("amazon.csv")
        flipkart_score = analyze_file("flipkart.csv")

        st.write(f"Amazon → {amazon_score}% Positive")
        st.write(f"Flipkart → {flipkart_score}% Positive")

        if amazon_score > flipkart_score:
            best = "Amazon"
        else:
            best = "Flipkart"

        st.success(f"🏆 Best Platform: {best}")

    elif user_input.lower() in ["pizza", "burger"]:
        st.subheader("🍔 Food Analysis")

        zomato_score = analyze_file("zomato.csv")
        swiggy_score = analyze_file("swiggy.csv")

        st.write(f"Zomato → {zomato_score}% Positive")
        st.write(f"Swiggy → {swiggy_score}% Positive")

        if zomato_score > swiggy_score:
            best = "Zomato"
        else:
            best = "Swiggy"

        st.success(f"🏆 Best Option: {best}")

    else:
        st.warning("Please enter valid product or food (shoe / pizza)")