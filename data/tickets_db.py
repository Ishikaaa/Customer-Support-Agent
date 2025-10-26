# Dummy ticket store used by the main app.
# Keep this small and realistic; you can expand or load from JSON/DB.

tickets = {
    "TKT-101": {
        "short_description": "Unable to login to employee portal",
        "long_description": "User reports that they cannot login to portal.company.com since yesterday after password reset. They receive 'invalid credentials' even after resetting password. MFA shows 'pending'.",
        "status": "Open",
        "assignee": "IT-Support-Team"
    },
    "TKT-102": {
        "short_description": "VPN disconnects frequently",
        "long_description": "VPN client (CorpVPN v5.0.8) disconnects every ~10 minutes for user in Mumbai office. Happened after the recent firewall changes.",
        "status": "Open",
        "assignee": "Network-Ops"
    },
    "TKT-103": {
        "short_description": "Outlook not receiving mail",
        "long_description": "Outlook desktop client not receiving incoming mails. Webmail works fine. User mailbox size 3.9GB (quota 5GB).",
        "status": "In Progress",
        "assignee": "Mail-Admin"
    }
}

def get_ticket(ticket_id):
    """
    Return ticket dict or None if not found
    """
    return tickets.get(ticket_id.upper())
