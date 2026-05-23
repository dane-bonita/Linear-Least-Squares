from flask import Flask, render_template, request, jsonify
import sys
import os

# Add utils folder to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from least_squares import least_squares_fit, predict

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/method')
def method():
    return render_template('method.html', 
                         method_name="Linear Least Squares",
                         degree=1)

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.get_json()
        
        # Input validation
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        x_values = data.get('x')
        y_values = data.get('y')
        degree = data.get('degree', 1)
        
        # Validate data
        if not x_values or not y_values:
            return jsonify({'error': 'Missing x or y values'}), 400
        
        if len(x_values) != len(y_values):
            return jsonify({'error': 'x and y must have same length'}), 400
        
        if len(x_values) < degree + 1:
            return jsonify({'error': f'Need at least {degree + 1} points for degree {degree}'}), 400
        
        if degree < 0 or degree > 5:
            return jsonify({'error': 'Degree must be between 0 and 5'}), 400
        
        # Calculate least squares
        coefficients = least_squares_fit(x_values, y_values, degree)
        
        # Generate predictions for plotting
        x_pred = [min(x_values) + i * (max(x_values) - min(x_values)) / 50 
                  for i in range(51)]
        y_pred = [predict(coefficients, x) for x in x_pred]
        
        return jsonify({
            'coefficients': coefficients,
            'x_pred': x_pred,
            'y_pred': y_pred,
            'r_squared': calculate_r_squared(y_values, [predict(coefficients, x) for x in x_values])
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def calculate_r_squared(y_actual, y_predicted):
    y_mean = sum(y_actual) / len(y_actual)
    ss_res = sum((y_actual[i] - y_predicted[i])**2 for i in range(len(y_actual)))
    ss_tot = sum((y - y_mean)**2 for y in y_actual)
    return 1 - (ss_res / ss_tot) if ss_tot != 0 else 0

if __name__ == '__main__':
    app.run(debug=True)