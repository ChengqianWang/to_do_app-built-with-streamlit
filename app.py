# Core Pkg
import streamlit as st

# EDA Pkgs
import pandas as pd

# DB Fxn
from db_fxn import *

# Data Vis
import plotly.express as px

def main():
    st.title("To-Do App")
    menu = ["Create", "Read", "Update", "Delete", "About"]

    create_table()
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Create":
        st.subheader("Add Item")

        # Layout
        col1, col2 = st.columns(2)
        with col1:
            task = st.text_area("Task To Do")
        with col2:
            task_status = st.selectbox("Status", ["To Do", "Doing", "Done"])
            task_due_date = st.date_input("Due Date")
        if st.button("Add Item"):
            add_data(task, task_status, task_due_date)
            st.success(f"Successfully Added Data: {task}")


    elif choice == "Read":

        st.subheader("View Item")
        data = view_all_data()
        with st.expander("View Data"):
            df_data = pd.DataFrame(data, columns=["Task", "Status", "Due Date"])
            st.dataframe(df_data)

        with st.expander("Task Status"):
            task_df = df_data["Status"].value_counts()
            task_df = task_df.reset_index()
            st.dataframe(task_df)
            p1 = px.pie(task_df, names='Status', values='count')
            st.plotly_chart(p1)




    elif choice == "Update":
        st.subheader("Edit/Update Item")
        data = view_all_data()
        with st.expander("View Current Data"):
            df_data = pd.DataFrame(data, columns=["Task", "Status", "Due Date"])
            st.dataframe(df_data)

        list_of_unique_tasks = [i[0] for i in view_unique_task()]
        # st.write(list_of_unique_tasks)
        selected = st.selectbox("Select a Task", list_of_unique_tasks)
        selected_result = get_task(selected)
        st.write(selected_result)
        if selected_result:
            task = selected_result[0][0]
            task_status = selected_result[0][1]
            task_due_date = selected_result[0][2]

            status_options = ["To Do", "Doing", "Done"]
            status_index = status_options.index(task_status)

            # Layout
            col1, col2 = st.columns(2)
            with col1:
                new_task = st.text_area("Task To Do", task)
            with col2:
                new_task_status = st.selectbox("Status", status_options, index=status_index)
                new_task_due_date = st.date_input("Due Date", pd.to_datetime(task_due_date).date())
            if st.button("Update Item"):
                update_task_data(new_task, new_task_status, new_task_due_date, task, task_status, task_due_date)
                st.success(f"Successfully Updated Data from [{task}] to [{new_task}]")

            updated_data = view_all_data()
            with st.expander("View Updated Data", expanded = True):
                df_updated_data = pd.DataFrame(updated_data, columns=["Task", "Status", "Due Date"])
                st.dataframe(df_updated_data)



    elif choice == "Delete":
        st.subheader("Delete Item")
        data = view_all_data()
        with st.expander("View Data", expanded=True):
            df_data = pd.DataFrame(data, columns=["Task", "Status", "Due Date"])
            st.dataframe(df_data)

        # Load current task list
        list_of_unique_tasks = [i[0] for i in view_unique_task()]
        selected_to_delete = st.selectbox("Select a Task to delete", list_of_unique_tasks)

        st.warning(f"Are you sure you want to delete task :: [{selected_to_delete}]?")

        if st.button("Delete This Task"):
            delete_task(selected_to_delete)
            st.warning(f"Successfully Deleted Task :: [{selected_to_delete}]")

        # Show the updated task list
        updated_data = view_all_data()

        with st.expander("View Updated Data", expanded=True):
            df_updated_data = pd.DataFrame(updated_data, columns=["Task", "Status", "Due Date"])
            st.dataframe(df_updated_data)





    else:
        st.subheader("About")


if __name__ == "__main__":
    main()