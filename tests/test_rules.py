# Tests for rule engine
import pytest
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from rules.engine import apply_rules, get_rules_list


@pytest.fixture
def sample_task_data():
    """Sample data for testing"""
    data = {
        'id': [1, 2, 3, 4],
        'task_name': ['Task 1', 'Task 2', 'Task 3', 'Task 4'],
        'amount': [500, 1500, 3500, 800],
        'category': ['admin', 'support', 'finance', 'support'],
        'status': ['pending', 'pending', 'pending', 'in_progress'],
        'assigned_to': [None, None, None, None],
        'priority': ['NORMAL', 'NORMAL', 'NORMAL', 'NORMAL']
    }
    return pd.DataFrame(data)


def test_priority_rule_high_amount(sample_task_data):
    """Test high priority for amounts > 1000"""
    result = apply_rules(sample_task_data)
    assert result.loc[result['id'] == 2, 'priority'].values[0] == 'HIGH'
    assert result.loc[result['id'] == 3, 'priority'].values[0] == 'HIGH'


def test_priority_rule_normal_amount(sample_task_data):
    """Test normal priority for amounts <= 1000"""
    result = apply_rules(sample_task_data)
    assert result.loc[result['id'] == 1, 'priority'].values[0] == 'NORMAL'
    assert result.loc[result['id'] == 4, 'priority'].values[0] == 'NORMAL'


def test_assignment_rule_support_category(sample_task_data):
    """Support tasks should be assigned to agent_1"""
    result = apply_rules(sample_task_data)
    assert result.loc[result['id'] == 2, 'assigned_to'].values[0] == 'agent_1'
    assert result.loc[result['id'] == 4, 'assigned_to'].values[0] == 'agent_1'


def test_assignment_rule_non_support_category(sample_task_data):
    """Non-support tasks shouldn't be auto-assigned"""
    result = apply_rules(sample_task_data)
    assigned_1 = result.loc[result['id'] == 1, 'assigned_to'].values[0]
    assert pd.isna(assigned_1) or assigned_1 is None or assigned_1 == ''


def test_status_escalation_rule(sample_task_data):
    """High-value pending tasks should be escalated"""
    result = apply_rules(sample_task_data)
    assert result.loc[result['id'] == 3, 'status'].values[0] == 'urgent'


def test_status_escalation_rule_not_applied(sample_task_data):
    """Low-value or non-pending tasks shouldn't be escalated"""
    result = apply_rules(sample_task_data)
    assert result.loc[result['id'] == 4, 'status'].values[0] == 'in_progress'
    assert result.loc[result['id'] == 1, 'status'].values[0] == 'pending'


def test_apply_rules_returns_dataframe(sample_task_data):
    """Should return a DataFrame"""
    result = apply_rules(sample_task_data)
    assert isinstance(result, pd.DataFrame)


def test_apply_rules_preserves_row_count(sample_task_data):
    """Shouldn't change row count"""
    original_count = len(sample_task_data)
    result = apply_rules(sample_task_data)
    assert len(result) == original_count


def test_get_rules_list():
    """Should return list of rules with required fields"""
    rules = get_rules_list()
    assert isinstance(rules, list)
    assert len(rules) > 0
    
    for rule in rules:
        assert 'id' in rule
        assert 'name' in rule
        assert 'description' in rule
        assert 'condition' in rule
        assert 'action' in rule

