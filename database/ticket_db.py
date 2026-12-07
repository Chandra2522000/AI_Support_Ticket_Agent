
import sqlite3
import os
from datetime import datetime


DB_PATH = "data/support_tickets.db"


def create_connection():

    os.makedirs("data", exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    return connection


def create_table():

    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE,
            customer_message TEXT,
            category TEXT,
            priority TEXT,
            reason TEXT,
            resolution TEXT,
            customer_response TEXT,
            escalation_required BOOLEAN,
            escalation_reason TEXT,
            assigned_team TEXT,
            status TEXT DEFAULT 'Open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add status column to existing databases if missing
    cursor.execute("PRAGMA table_info(tickets)")
    columns = [column[1] for column in cursor.fetchall()]

    if "status" not in columns:
        cursor.execute("""
            ALTER TABLE tickets
            ADD COLUMN status TEXT DEFAULT 'Open'
        """)

    connection.commit()
    connection.close()


def save_ticket(ticket_data):

    connection = create_connection()

    cursor = connection.cursor()

    ticket_id = "TKT-" + datetime.now().strftime(
        "%Y%m%d%H%M%S%f"
    )

    cursor.execute("""
        INSERT INTO tickets (
            ticket_id,
            customer_message,
            category,
            priority,
            reason,
            resolution,
            customer_response,
            escalation_required,
            escalation_reason,
            assigned_team,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        ticket_id,
        ticket_data["customer_message"],
        ticket_data["category"],
        ticket_data["priority"],
        ticket_data["reason"],
        ticket_data["resolution"],
        ticket_data["customer_response"],
        ticket_data["escalation_required"],
        ticket_data["escalation_reason"],
        ticket_data["assigned_team"],
        "Open"
    ))

    connection.commit()
    connection.close()

    return ticket_id


def get_all_tickets():

    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            ticket_id,
            customer_message,
            category,
            priority,
            assigned_team,
            status,
            created_at
        FROM tickets
        ORDER BY created_at DESC
    """)

    rows = cursor.fetchall()

    columns = [
        description[0]
        for description in cursor.description
    ]

    tickets = [
        dict(zip(columns, row))
        for row in rows
    ]

    connection.close()

    return tickets


def update_ticket_status(ticket_id, new_status):

    allowed_statuses = [
        "Open",
        "In Progress",
        "Resolved"
    ]

    if new_status not in allowed_statuses:
        raise ValueError("Invalid ticket status")

    connection = create_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status = ?
        WHERE ticket_id = ?
    """, (new_status, ticket_id))

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated


if __name__ == "__main__":

    create_table()

    print("Ticket database is ready!")

    print("Existing tickets:", len(get_all_tickets()))
