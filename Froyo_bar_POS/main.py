import read_menu
import orders
from froyo_order import FroyoOrder

import streamlit as st

st.set_page_config(page_title="Froyo Bar POS", page_icon="🍦", layout="wide")
st.title("🍦 Froyo Bar POS")
st.write(
    "Choose your flavor, customize your toppings, enter the weight, then review and complete your order."
)
st.warning(
    "Allergy notice: Ingredient and allergen information has not been verified. Shared equipment may cause cross-contact. Ask staff for verified information before ordering; no item is confirmed allergy-safe."
)
menu = read_menu.read_menu()
st.markdown(
    """
<style>
/* Main background */
.stApp {
    background-color: #FFF7FB;
}

/* Headings */
h1, h2, h3 {
    color: #B83270;
    font-family: 'Arial', sans-serif;
}

/* Buttons */
.stButton > button {
    background-color: #F5A9C8;
    color: #682B49;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #E77CAC;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FCE4EF;
}

/* Input fields */
div[data-baseweb="select"] > div,
.stNumberInput input,
.stTextInput input {
    border-radius: 10px;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #F7D7E5;
}
</style>
""",
    unsafe_allow_html=True,
)
if "current_tab" not in st.session_state:
    st.session_state.current_tab = "🍦 Flavors"
def go_to_tab(tab_name):
    st.session_state.current_tab
tab1, tab2, tab3 = st.tabs(["🍦 Flavors", "🍓 Toppings", "💳 Checkout"], default=st.session_state.current_tab)

with tab1:
    st.button(
        "Next -->",
        key="next_flavors",
        on_click=go_to_tab,
        args=("🍓 Toppings,"))
    st.header("Enter Employee ID")
    employee = st.text_input("Employee ID", key="employee")
    st.subheader("Choose Your Flavor")

    flavors = ["Vanilla", "Chocolate", "Twist", "Cake Batter", "Marshmallow", "Matcha"]

    flavor = st.radio("Available Flavors", flavors, horizontal=True)

    ounces = st.number_input("Weight (oz)", min_value=1.0, value=5.0, step=0.5)

with tab2:
    st.button(
        "<-- Back",
        key="back_toppings",
        on_click=go_to_tab,
        args=("🍦 Flavors",))
    st.button(
            "Next -->",
            key="next_toppings",
            on_click=go_to_tab,
            args=("💳 Checkout",))
    st.subheader("Add Your Toppings")

    toppings = st.multiselect(
        "Select Toppings",
        ["Strawberries", "Sprinkles", "Oreos", "Chocolate Chips", "Gummy Bears"],
    )

    sauce = st.selectbox(
        "Choose a Sauce", ["None", "Chocolate", "Caramel", "Strawberry"]
    )

with tab3:
    st.button(
            "<-- Back",
            key="back_checkout",
            on_click=go_to_tab,
            args=("🍓 Toppings",))
    st.subheader("Your Order")

    total = ounces * 1.50

    st.write(f"**Flavor:** {flavor}")
    st.write(f"**Weight:** {ounces} oz")
    st.write(f"**Toppings:** {', '.join(toppings) or 'None'}")
    st.write(f"**Sauce:** {sauce}")

    st.metric("Total", f"${total:.2f}")

    if st.button("💗 Complete Order", type="primary"):
        st.success("Order completed!")


def main():
    print("Welcome to the Froyo Bar!")
    while True:
        print("\n1. New order  2. View order  3. Edit order  4. Delete order")
        print("5. View employee  6. Edit employee  7. Delete employee  8. Exit")
        choice = input("Select an option (1-8): ").strip()
        if choice == "1":
            emp_id = employees.get_employee()
            if emp_id is not None:
                order_num = orders.get_order(emp_id)
                if order_num:
                    orders.confirm_order(order_num)
                    print_orders.print_label(order_num, emp_id)
        elif choice == "2":
            orders.show_order(input("Order number: ").strip())
        elif choice == "3":
            orders.update_order(input("Order number: ").strip())
        elif choice == "4":
            orders.delete_order(input("Order number: ").strip())
        elif choice == "5":
            emp = employees.read_employee(input("Employee ID: ").strip())
            print(emp if emp else "Employee not found.")
        elif choice == "6":
            employees.update_employee(input("Employee ID: ").strip())
        elif choice == "7":
            employees.delete_employee(input("Employee ID: ").strip())
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Choose a number from 1 to 8.")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()

