import streamlit as st

# -------------------------------
# PASSENGER CLASSES
# -------------------------------

class Passenger:
    def __init__(self, pid, name, flightNum, seatNum):
        self.pid = pid
        self.name = name
        self.flightNum = flightNum
        self.seatNum = seatNum

    def display(self):
        return f"ID: {self.pid} | Name: {self.name} | Flight: {self.flightNum} | Seat: {self.seatNum}"


class EconomyPassenger(Passenger):
    pass


class BusinessClassPassenger(Passenger):
    pass


# -------------------------------
# SESSION STATE (to persist data)
# -------------------------------

if "passengers" not in st.session_state:
    st.session_state.passengers = []

if "cancelled" not in st.session_state:
    st.session_state.cancelled = []


# -------------------------------
# FUNCTIONS
# -------------------------------

def add_passenger(pid, name, flightNum, seatNum, pClass):
    if pClass == "business":
        p = BusinessClassPassenger(pid, name, flightNum, seatNum)
    else:
        p = EconomyPassenger(pid, name, flightNum, seatNum)
    st.session_state.passengers.append(p)


def cancel_passenger(pid):
    for p in st.session_state.passengers:
        if p.pid == pid:
            st.session_state.cancelled.append(p)
            st.session_state.passengers.remove(p)
            return True
    return False


def binary_search(pid):
    sorted_list = sorted(st.session_state.passengers, key=lambda x: x.pid)
    low, high = 0, len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid].pid == pid:
            return sorted_list[mid]
        elif pid < sorted_list[mid].pid:
            high = mid - 1
        else:
            low = mid + 1
    return None


# -------------------------------
# UI
# -------------------------------

st.title("✈️ Airline Ticket Booking System")

menu = st.selectbox(
    "Select an option",
    [
        "Add Booking",
        "Cancel Booking",
        "Search By Name",
        "Sort By Name",
        "Search By Passenger ID",
        "String Operations",
        "Show All Bookings",
        "Show Cancelled Bookings"
    ]
)

# -------------------------------
# MENU LOGIC
# -------------------------------

if menu == "Add Booking":
    pid = st.text_input("Passenger ID")
    name = st.text_input("Passenger Name")
    flightNum = st.text_input("Flight Number")
    seatNum = st.text_input("Seat Number")
    pClass = st.selectbox("Passenger Class", ["economy", "business"])

    if st.button("Add Passenger"):
        if pid and name:
            add_passenger(pid, name, flightNum, seatNum, pClass)
            st.success("Booking Successful!")
        else:
            st.warning("Please fill all required fields")

elif menu == "Cancel Booking":
    pid = st.text_input("Enter Passenger ID to cancel")
    if st.button("Cancel Booking"):
        if cancel_passenger(pid):
            st.success("Booking Cancelled")
        else:
            st.error("Passenger not found")

elif menu == "Search By Name":
    search = st.text_input("Enter name to search").lower()
    if search:
        found = False
        for p in st.session_state.passengers:
            if search in p.name.lower():
                st.write(p.display())
                found = True
        if not found:
            st.info("No match found")

elif menu == "Sort By Name":
    sorted_list = sorted(st.session_state.passengers, key=lambda x: x.name.lower())
    if not sorted_list:
        st.info("No bookings available")
    for p in sorted_list:
        st.write(p.display())

elif menu == "Search By Passenger ID":
    pid = st.text_input("Enter Passenger ID")
    if st.button("Search"):
        result = binary_search(pid)
        if result:
            st.success("Passenger Found")
            st.write(result.display())
        else:
            st.error("Passenger not found")

elif menu == "String Operations":
    for p in st.session_state.passengers:
        st.write(f"Passenger: {p.name}")
        st.write("Uppercase:", p.name.upper())
        st.write("Lowercase:", p.name.lower())
        st.write("First Letter:", p.name[0])
        st.write("Last Letter:", p.name[-1])
        st.write("Reversed:", p.name[::-1])
        st.write("---")

elif menu == "Show All Bookings":
    if not st.session_state.passengers:
        st.info("No bookings available")
    else:
        for p in st.session_state.passengers:
            st.write(p.display())

elif menu == "Show Cancelled Bookings":
    if not st.session_state.cancelled:
        st.info("No cancelled bookings")
    else:
        for p in st.session_state.cancelled:
            st.write(p.display())
