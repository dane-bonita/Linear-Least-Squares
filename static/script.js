async function calculateFit() {
    const degree = parseInt(document.getElementById('degree').value);
    const dataInput = document.getElementById('data-input').value;
    const errorDiv = document.getElementById('error');
    const resultsDiv = document.getElementById('results');
    
    // Hide previous results
    resultsDiv.style.display = 'none';
    errorDiv.style.display = 'none';
    
    try {
        // Parse JSON input
        const data = JSON.parse(dataInput);
        
        if (!data.x || !data.y) {
            throw new Error('Missing x or y arrays in JSON');
        }
        
        if (!Array.isArray(data.x) || !Array.isArray(data.y)) {
            throw new Error('x and y must be arrays');
        }
        
        // Send to server
        const response = await fetch('/calculate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                x: data.x,
                y: data.y,
                degree: degree
            })
        });
        
        const result = await response.json();
        
        if (result.error) {
            throw new Error(result.error);
        }
        
        // Display coefficients
        const coeffDiv = document.getElementById('coefficients');
        let coeffHtml = '<h4>Polynomial Coefficients:</h4><ul>';
        for (let i = 0; i < result.coefficients.length; i++) {
            coeffHtml += `<li>a${i} = ${result.coefficients[i].toFixed(6)}</li>`;
        }
        coeffHtml += '</ul>';
        coeffDiv.innerHTML = coeffHtml;
        
        // Display R-squared
        const r2Div = document.getElementById('r-squared');
        r2Div.innerHTML = `<p><strong>R² = ${result.r_squared.toFixed(6)}</strong></p>`;
        
        // Create plot
        const originalData = JSON.parse(dataInput);
        const trace1 = {
            x: originalData.x,
            y: originalData.y,
            mode: 'markers',
            type: 'scatter',
            name: 'Original Data',
            marker: { size: 10, color: 'red' }
        };
        
        const trace2 = {
            x: result.x_pred,
            y: result.y_pred,
            mode: 'lines',
            type: 'scatter',
            name: `Degree ${degree} Polynomial Fit`,
            line: { color: 'blue', width: 2 }
        };
        
        const layout = {
            title: 'Least Squares Fit',
            xaxis: { title: 'x' },
            yaxis: { title: 'y' },
            hovermode: 'closest'
        };
        
        Plotly.newPlot('plot', [trace1, trace2], layout);
        
        resultsDiv.style.display = 'block';
        
    } catch (error) {
        errorDiv.textContent = `Error: ${error.message}`;
        errorDiv.style.display = 'block';
        console.error(error);
    }
}