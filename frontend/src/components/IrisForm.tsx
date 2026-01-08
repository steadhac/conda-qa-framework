/**
 * IrisForm.tsx
 *
 * Form component for submitting Iris flower measurements and displaying predictions.
 * 
 * This component:
 * - Collects four measurement inputs (sepal length/width, petal length/width)
 * - Validates input via HTML5 required attributes
 * - Sends POST request to FastAPI backend
 * - Displays prediction result or error message
 * - Handles loading states and error scenarios
 *
 * API Endpoint: http://127.0.0.1:8001/predict
 * Expected Response: {"prediction": number, "class_name": string}
 *
 * Author: Carolina Steadham
 * Date: 2026-01-06
 */

import React, { useState } from "react";
import { IrisRequest, IrisResponse } from "../types/Iris";

// API endpoint URL - can be moved to environment variable in production
const API_URL = "http://127.0.0.1:8001/predict";

/**
 * Default form values matching typical Iris setosa measurements
 */
const defaultForm: IrisRequest = {
  sepal_length: 5.1,
  sepal_width: 3.5,
  petal_length: 1.4,
  petal_width: 0.2,
};

/**
 * IrisForm Component
 * 
 * Renders a form for Iris flower prediction with real-time feedback.
 * 
 * @component
 * @returns {JSX.Element} The rendered form component
 */
export const IrisForm: React.FC = () => {
  // State: Current form input values
  const [form, setForm] = useState<IrisRequest>(defaultForm);
  
  // State: Prediction result from API
  const [result, setResult] = useState<IrisResponse | null>(null);
  
  // State: Loading indicator during API call
  const [loading, setLoading] = useState(false);
  
  // State: Error message to display to user
  const [error, setError] = useState<string | null>(null);

  /**
   * Handles input field changes and updates form state
   * 
   * @param {React.ChangeEvent<HTMLInputElement>} e - Input change event
   */
  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [e.target.name]: parseFloat(e.target.value) });
  };

  /**
   * Handles form submission and API request
   * 
   * Workflow:
   * 1. Prevents default form submission
   * 2. Sets loading state and clears previous results/errors
   * 3. Sends POST request to backend with form data
   * 4. Updates state based on response or error
   * 
   * @param {React.FormEvent} e - Form submit event
   */
  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    
    console.log('=== FRONTEND DEBUG ===');
    console.log('Submitting form with data:', form);
    console.log('API URL:', API_URL);
    
    try {
      console.log('Sending POST request...');
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });
      
      console.log('Response status:', res.status);
      console.log('Response OK:', res.ok);
      
      if (!res.ok) {
        const errorText = await res.text();
        console.error('Error response body:', errorText);
        throw new Error(`API error: ${res.status}`);
      }
      
      const data: IrisResponse = await res.json();
      console.log('Success! Response data:', data);
      setResult(data);
    } catch (err) {
      console.error('=== ERROR CAUGHT ===');
      console.error('Error type:', err instanceof Error ? err.constructor.name : typeof err);
      console.error('Error message:', err instanceof Error ? err.message : err);
      console.error('Full error:', err);
      setError("Failed to get prediction. Make sure the backend is running at http://127.0.0.1:8001");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 600, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
        <h2>Iris Species Prediction</h2>
        
        {/* Sepal Length Input */}
        <div>
          <label htmlFor="sepal_length" style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
            Sepal Length (cm):
          </label>
          <input
            type="number"
            step="0.1"
            id="sepal_length"
            name="sepal_length"
            value={form.sepal_length}
            onChange={handleChange}
            required
            aria-label="Sepal length in centimeters"
            style={{ width: "100%", padding: "8px", fontSize: "16px" }}
          />
        </div>
        
        {/* Sepal Width Input */}
        <div>
          <label htmlFor="sepal_width" style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
            Sepal Width (cm):
          </label>
          <input
            type="number"
            step="0.1"
            id="sepal_width"
            name="sepal_width"
            value={form.sepal_width}
            onChange={handleChange}
            required
            aria-label="Sepal width in centimeters"
            style={{ width: "100%", padding: "8px", fontSize: "16px" }}
          />
        </div>
        
        {/* Petal Length Input */}
        <div>
          <label htmlFor="petal_length" style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
            Petal Length (cm):
          </label>
          <input
            type="number"
            step="0.1"
            id="petal_length"
            name="petal_length"
            value={form.petal_length}
            onChange={handleChange}
            required
            aria-label="Petal length in centimeters"
            style={{ width: "100%", padding: "8px", fontSize: "16px" }}
          />
        </div>
        
        {/* Petal Width Input */}
        <div>
          <label htmlFor="petal_width" style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
            Petal Width (cm):
          </label>
          <input
            type="number"
            step="0.1"
            id="petal_width"
            name="petal_width"
            value={form.petal_width}
            onChange={handleChange}
            required
            aria-label="Petal width in centimeters"
            style={{ width: "100%", padding: "8px", fontSize: "16px" }}
          />
        </div>
        
        {/* Submit Button with loading state */}
        <button 
          type="submit" 
          disabled={loading}
          style={{
            padding: "12px 24px",
            fontSize: "16px",
            fontWeight: "bold",
            backgroundColor: loading ? "#ccc" : "#007bff",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: loading ? "not-allowed" : "pointer",
            marginTop: "1rem"
          }}
        >
          {loading ? "Predicting..." : "Predict Species"}
        </button>
        
        {/* Success Result Display */}
        {result && (
          <div style={{ 
            marginTop: "20px", 
            padding: "16px", 
            backgroundColor: "#d4edda",
            border: "1px solid #c3e6cb",
            borderRadius: "4px"
          }}>
            <h3 style={{ marginTop: 0 }}>Prediction Result</h3>
            <p style={{ fontSize: "18px", margin: "8px 0" }}>
              Species: <strong>{result.class_name}</strong>
            </p>
            <p style={{ fontSize: "14px", color: "#666", margin: "4px 0" }}>
              Class Index: {result.prediction}
            </p>
          </div>
        )}
        
        {/* Error Message Display */}
        {error && (
          <div style={{ 
            marginTop: "20px", 
            padding: "16px", 
            backgroundColor: "#f8d7da",
            border: "1px solid #f5c6cb",
            borderRadius: "4px",
            color: "#721c24"
          }}>
            <strong>Error:</strong> {error}
          </div>
        )}
      </form>
    </div>
  );
};
export default IrisForm;
