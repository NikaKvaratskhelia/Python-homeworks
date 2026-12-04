import streamlit as st

CATEGORIES = ["საკვები", "ტრანსპორტი", "სხვა"]

st.set_page_config(page_title="პირადი ბიუჯეტის ტრეკერი", layout="centered")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.title("პირადი ბიუჯეტის ტრეკერი")
st.caption("ინტერაქტიული ვებ-აპლიკაცია ყოველდღიური ხარჯების აღრიცხვისთვის")

with st.sidebar:
    st.header("ახალი ხარჯის დამატება")
    name = st.text_input("ხარჯის დასახელება", placeholder="მაგ: ყავა, სადილი")
    amount = st.number_input("თანხა (₾)", min_value=0.0, step=0.5, format="%.2f")
    category = st.selectbox("კატეგორია", CATEGORIES)

    if st.button("დამატება", use_container_width=True):
        cleaned_name = name.strip()
        if not cleaned_name:
            st.warning("გთხოვთ შეიყვანოთ ხარჯის დასახელება.")
        elif amount <= 0:
            st.warning("თანხა უნდა იყოს 0-ზე მეტი.")
        else:
            st.session_state.expenses.append(
                {
                    "დასახელება": cleaned_name,
                    "კატეგორია": category,
                    "თანხა (₾)": round(float(amount), 2),
                }
            )
            st.success("ხარჯი დაემატა.")

    if st.button("სიის გასუფთავება", use_container_width=True):
        st.session_state.expenses.clear()

selected_filter = st.selectbox("კატეგორიით ფილტრი", ["ყველა", *CATEGORIES])

if selected_filter == "ყველა":
    filtered_expenses = st.session_state.expenses
else:
    filtered_expenses = [
        item for item in st.session_state.expenses if item["კატეგორია"] == selected_filter
    ]

total_amount = sum(item["თანხა (₾)"] for item in filtered_expenses)
st.metric("ჯამური თანხა", f"{total_amount:.2f} ₾")

if filtered_expenses:
    st.dataframe(filtered_expenses, use_container_width=True, hide_index=True)
else:
    st.info("ხარჯები ჯერ არ არის დამატებული.")
