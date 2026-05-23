import streamlit as st
from datetime import date

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="Smart Todo App",
    page_icon="🚀",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #1e293b);
    color: white;
}

h1, h2, h3 {
    color: white;
}

.task-card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 20px;
    margin-bottom: 15px;
}

.priority-high {
    color: #ef4444;
    font-weight: bold;
}

.priority-medium {
    color: #f59e0b;
    font-weight: bold;
}

.priority-low {
    color: #22c55e;
    font-weight: bold;
}

.deadline-text {
    color: #93c5fd;
    font-size: 14px;
}

.overdue {
    color: red;
    font-weight: bold;
}

.stButton button {
    width: 100%;
    border-radius: 12px;
    background-color: #3b82f6;
    color: white;
    border: none;
    padding: 10px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #2563eb;
}

</style>
""", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================

if "tasks" not in st.session_state:
    st.session_state.tasks = []

# =========================
# HEADER
# =========================

st.title("🚀 Smart Productivity App")
st.caption("Modern To Do List dengan Deadline & Kalender")

st.divider()

# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.header("➕ Tambah Tugas")

    tugas = st.text_input("Nama tugas")

    prioritas = st.selectbox(
        "Prioritas",
        ["High", "Medium", "Low"]
    )

    deadline = st.date_input(
        "Deadline Tugas",
        min_value=date.today()
    )

    if st.button("Tambah Tugas"):

        if tugas != "":

            st.session_state.tasks.append({
                "nama": tugas,
                "prioritas": prioritas,
                "deadline": deadline,
                "done": False
            })

# =========================
# STATISTIK
# =========================

total = len(st.session_state.tasks)

done = len([
    t for t in st.session_state.tasks
    if t["done"]
])

if total > 0:
    progress = done / total
else:
    progress = 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📋 Total Task", total)

with col2:
    st.metric("✅ Completed", done)

with col3:
    st.metric("🔥 Progress", f"{int(progress*100)}%")

st.progress(progress)

st.divider()

# =========================
# TASK LIST
# =========================

st.subheader("📝 Your Tasks")

if total == 0:
    st.info("Belum ada tugas")

today = date.today()

for i, task in enumerate(st.session_state.tasks):

    if task["prioritas"] == "High":
        priority_class = "priority-high"

    elif task["prioritas"] == "Medium":
        priority_class = "priority-medium"

    else:
        priority_class = "priority-low"

    with st.container():

        st.markdown('<div class="task-card">', unsafe_allow_html=True)

        col1, col2 = st.columns([8,1])

        with col1:

            checked = st.checkbox(
                task["nama"],
                value=task["done"],
                key=f"check_{i}"
            )

            st.session_state.tasks[i]["done"] = checked

            st.markdown(
                f'<p class="{priority_class}">{task["prioritas"]} Priority</p>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<p class="deadline-text">📅 Deadline: {task["deadline"]}</p>',
                unsafe_allow_html=True
            )

            # CEK TERLAMBAT
            if task["deadline"] < today and not task["done"]:
                st.markdown(
                    '<p class="overdue">⚠️ Deadline Terlewat</p>',
                    unsafe_allow_html=True
                )

        with col2:

            if st.button("❌", key=f"delete_{i}"):

                st.session_state.tasks.pop(i)

                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

st.divider()

st.caption("Built with ❤️ using Streamlit")