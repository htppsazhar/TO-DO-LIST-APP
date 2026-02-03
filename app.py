import streamlit as st

# Initialize task list in session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

st.title("📝 To-Do App")

# ---- Add Task Section ----
st.subheader("Add a Task")
new_task = st.text_input("Enter a new task")

if st.button("Add Task"):
    if new_task.strip():
        st.session_state.tasks.append(new_task)
        st.success("Task added successfully!")
    else:
        st.warning("Task cannot be empty.")

# ---- View Tasks Section ----
st.subheader("Your Tasks")

if len(st.session_state.tasks) == 0:
    st.info("No tasks available.")
else:
    for i, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([4, 1])
        col1.write(f"{i + 1}. {task}")

        if col2.button("❌", key=i):
            st.session_state.tasks.pop(i)
            st.rerun()
