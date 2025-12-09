# Flask API for task automation
from flask import Flask, jsonify
import pandas as pd
import os
from rules.engine import apply_rules, get_rules_list

app = Flask(__name__)

# CSV file path
TASKS_CSV_PATH = os.path.join('data', 'tasks.csv')


def load_tasks():
    """Load tasks from CSV"""
    if not os.path.exists(TASKS_CSV_PATH):
        raise FileNotFoundError(f"Tasks file not found at {TASKS_CSV_PATH}")
    
    return pd.read_csv(TASKS_CSV_PATH)


@app.route('/apply-rules', methods=['GET'])
def apply_rules_endpoint():
    """Apply rules to tasks and return JSON"""
    try:
        df = load_tasks()
        processed_df = apply_rules(df)
        result = processed_df.to_dict(orient='records')
        
        return jsonify({
            'status': 'success',
            'message': 'Rules applied successfully',
            'data': result,
            'count': len(result)
        }), 200
        
    except FileNotFoundError as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 404
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Something went wrong: {str(e)}'
        }), 500


@app.route('/stats', methods=['GET'])
def stats_endpoint():
    """Get stats for numeric columns"""
    try:
        df = load_tasks()
        numeric_stats = df.describe().to_dict()
        
        # TODO: maybe add more stats later?
        stats = {
            'summary': numeric_stats,
            'total_tasks': len(df),
            'columns': {
                'numeric': df.select_dtypes(include=['number']).columns.tolist(),
                'categorical': df.select_dtypes(include=['object']).columns.tolist()
            },
            'missing_values': df.isnull().sum().to_dict()
        }
        
        return jsonify({
            'status': 'success',
            'statistics': stats
        }), 200
        
    except FileNotFoundError as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 404
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Something went wrong: {str(e)}'
        }), 500


@app.route('/rules', methods=['GET'])
def rules_endpoint():
    """List all available rules"""
    try:
        rules = get_rules_list()
        return jsonify({
            'status': 'success',
            'rules': rules,
            'count': len(rules)
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Something went wrong: {str(e)}'
        }), 500


@app.route('/', methods=['GET'])
def index():
    """API info"""
    return jsonify({
        'name': 'Rule-Based Task Automation Engine API',
        'version': '1.0.0',
        'endpoints': {
            '/apply-rules': 'Apply rule-based transformations to task data',
            '/stats': 'Get statistical summary of task data',
            '/rules': 'Get list of available rules'
        }
    }), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

