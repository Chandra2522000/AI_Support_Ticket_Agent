
import streamlit as st
import pandas as pd

from agents.workflow import app as support_workflow

from database.ticket_db import (
    create_table,
    save_ticket,
    get_all_tickets,
    update_ticket_status
)


# =====================================
# INITIALIZE DATABASE
# =====================================

create_table()


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Support Ticket Agent",
    page_icon="🎧",
    layout="wide"
)


# =====================================
# DASHBOARD HEADING
# =====================================

st.title("🎧 AI-Powered Support Ticket Resolution Agent")

st.write(
    "Submit your support issue and let our AI agents "
    "analyze, research, and recommend a solution."
)

st.divider()


# =====================================
# SECTION 1: TICKET SUBMISSION
# =====================================

st.header("📝 Submit a Support Ticket")

customer_message = st.text_area(
    "Describe your support issue:",
    placeholder="Example: I forgot my password and cannot log in.",
    height=150
)


if st.button("Submit Support Ticket", type="primary"):

    if customer_message.strip():

        try:

            with st.spinner("AI agents are processing your ticket..."):

                result = support_workflow.invoke({
                    "customer_message": customer_message
                })

                ticket_id = save_ticket(result)

            st.success("Ticket processed successfully!")

            st.write("**Ticket ID:**", ticket_id)

            # Classification
            st.subheader("Ticket Classification")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Category", result["category"])

            with col2:
                st.metric("Priority", result["priority"])

            st.write("**Reason:**", result["reason"])

            st.divider()

            # Resolution
            st.subheader("Recommended Resolution")

            st.write(result["resolution"])

            st.divider()

            # Customer response
            st.subheader("Customer Response")

            st.info(result["customer_response"])

            st.divider()

            # Escalation
            st.subheader("Escalation Details")

            if result["escalation_required"]:

                st.warning("Human Support Required")

            else:

                st.success("Handled by AI Support Agent")

            st.write("**Reason:**", result["escalation_reason"])

            st.write("**Assigned Team:**", result["assigned_team"])

        except Exception as e:

            st.error(f"Ticket processing failed: {e}")

    else:

        st.error("Please enter a support issue.")


# =====================================
# SECTION 2: LOAD TICKET DATA
# =====================================

st.divider()

tickets = get_all_tickets()


if tickets:

    df = pd.DataFrame(tickets)


    # =====================================
    # SECTION 3: TICKET ANALYTICS
    # =====================================

    st.header("📊 Ticket Analytics")

    total_tickets = len(df)

    high_tickets = len(
        df[df["priority"].str.lower() == "high"]
    )

    critical_tickets = len(
        df[df["priority"].str.lower() == "critical"]
    )

    escalated_tickets = len(
        df[df["assigned_team"] == "Human Support Team"]
    )

    # Ticket status counts
    open_tickets = len(
        df[df["status"] == "Open"]
    )

    in_progress_tickets = len(
        df[df["status"] == "In Progress"]
    )

    resolved_tickets = len(
        df[df["status"] == "Resolved"]
    )


    # First row: General analytics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Tickets", total_tickets)

    with col2:
        st.metric("High Priority", high_tickets)

    with col3:
        st.metric("Critical Priority", critical_tickets)

    with col4:
        st.metric("Escalated Tickets", escalated_tickets)


    # Second row: Status analytics
    st.subheader("Ticket Status Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Open Tickets", open_tickets)

    with col2:
        st.metric("In Progress", in_progress_tickets)

    with col3:
        st.metric("Resolved Tickets", resolved_tickets)


    # =====================================
    # SECTION 4: TICKET HISTORY
    # =====================================

    st.divider()

    st.header("📋 Ticket History")

    # Search
    search_text = st.text_input(
        "🔍 Search by Ticket ID or Customer Issue"
    )

    filtered_df = df.copy()

    if search_text:

        filtered_df = filtered_df[
            filtered_df["ticket_id"].str.contains(
                search_text,
                case=False,
                na=False
            )
            |
            filtered_df["customer_message"].str.contains(
                search_text,
                case=False,
                na=False
            )
        ]

    # Category filter
    categories = ["All"] + sorted(
        df["category"].dropna().unique().tolist()
    )

    selected_category = st.selectbox(
        "Filter by Category",
        categories
    )

    if selected_category != "All":

        filtered_df = filtered_df[
            filtered_df["category"] == selected_category
        ]

    # Priority filter
    priorities = ["All"] + sorted(
        df["priority"].dropna().unique().tolist()
    )

    selected_priority = st.selectbox(
        "Filter by Priority",
        priorities
    )

    if selected_priority != "All":

        filtered_df = filtered_df[
            filtered_df["priority"] == selected_priority
        ]

    st.write("**Matching Tickets:**", len(filtered_df))


    # Display individual tickets
    for _, ticket in filtered_df.iterrows():

        with st.expander(
            f"{ticket['ticket_id']} - "
            f"{ticket['category']} ({ticket['priority']})"
        ):

            st.write("**Customer Issue:**", ticket["customer_message"])

            st.write("**Category:**", ticket["category"])

            st.write("**Priority:**", ticket["priority"])

            st.write("**Assigned Team:**", ticket["assigned_team"])

            st.write("**Current Status:**", ticket["status"])

            st.write("**Created At:**", ticket["created_at"])

            # Status management
            statuses = [
                "Open",
                "In Progress",
                "Resolved"
            ]

            current_status = ticket["status"]

            if current_status not in statuses:
                current_status = "Open"

            new_status = st.selectbox(
                "Update Ticket Status",
                statuses,
                index=statuses.index(current_status),
                key=f"status_{ticket['ticket_id']}"
            )

            if st.button(
                "Update Status",
                key=f"update_{ticket['ticket_id']}"
            ):

                success = update_ticket_status(
                    ticket["ticket_id"],
                    new_status
                )

                if success:

                    st.success("Ticket status updated successfully!")

                    st.rerun()

                else:

                    st.error("Unable to update ticket status.")


    # =====================================
    # SECTION 5: CATEGORY ANALYSIS
    # =====================================

    st.divider()

    st.header("📈 Ticket Category Analysis")

    category_counts = df["category"].value_counts()

    st.bar_chart(category_counts)


    # =====================================
    # SECTION 6: PRIORITY ANALYSIS
    # =====================================

    st.header("🎯 Ticket Priority Analysis")

    priority_counts = df["priority"].value_counts()

    st.bar_chart(priority_counts)


    # =====================================
    # SECTION 7: STATUS ANALYSIS
    # =====================================

    st.header("📊 Ticket Status Analysis")

    status_counts = df["status"].value_counts()

    st.bar_chart(status_counts)


else:

    st.header("📊 Ticket Analytics")

    st.info("No support tickets found. Submit your first ticket!")


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI-Powered Support Ticket Resolution Agent | "
    "Python | LangChain | LangGraph | RAG | FAISS | "
    "Ollama | Streamlit | SQLite"
)
