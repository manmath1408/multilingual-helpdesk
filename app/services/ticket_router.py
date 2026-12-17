
def route_ticket(category):

    routing_rules = {
        "Billing": "Billing Team",
        "Technical": "Technical Support Team",
        "Account": "Account Support Team",
        "Security": "Security Team",
        "Other": "General Support Team"
    }

    assigned_team = routing_rules.get(
        category,
        "General Support Team"
    )

    return assigned_team


if __name__ == "__main__":

    test_categories = [
        "Billing",
        "Technical",
        "Account",
        "Security",
        "Other"
    ]

    for category in test_categories:

        team = route_ticket(category)

        print("Category:", category)
        print("Assigned Team:", team)
        print("-" * 40)
