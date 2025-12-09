# Rule engine for task automation
import pandas as pd


def apply_rules(df):
    """
    Apply rules to task dataframe
    
    Rules:
    1. amount > 1000 -> priority = HIGH
    2. category == support -> assigned_to = agent_1
    3. amount > 3000 and pending -> status = urgent
    """
    result_df = df.copy()  # don't modify original
    
    # Priority rule
    result_df['priority'] = result_df['amount'].apply(
        lambda x: 'HIGH' if x > 1000 else 'NORMAL'
    )
    
    # Auto-assign support tasks
    result_df.loc[result_df['category'] == 'support', 'assigned_to'] = 'agent_1'
    
    # Escalate high-value pending tasks
    # Could add more conditions here later if needed
    high_value_pending = (result_df['amount'] > 3000) & (result_df['status'] == 'pending')
    result_df.loc[high_value_pending, 'status'] = 'urgent'
    
    return result_df


def get_rules_list():
    """Returns list of all rules"""
    rules = [
        {
            "id": 1,
            "name": "Priority Rule",
            "description": "If amount > 1000, set priority to 'HIGH', otherwise 'NORMAL'",
            "condition": "amount > 1000",
            "action": "priority = 'HIGH'"
        },
        {
            "id": 2,
            "name": "Assignment Rule",
            "description": "If category == 'support', assign task to 'agent_1'",
            "condition": "category == 'support'",
            "action": "assigned_to = 'agent_1'"
        },
        {
            "id": 3,
            "name": "Status Escalation Rule",
            "description": "If amount > 3000 and status == 'pending', set status to 'urgent'",
            "condition": "amount > 3000 AND status == 'pending'",
            "action": "status = 'urgent'"
        }
    ]
    return rules

