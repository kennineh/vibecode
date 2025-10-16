
import os
import google.generativeai as genai
import requests
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import io


# --- Configuration ---
# It's recommended to use environment variables for sensitive data
GEMINI_API_KEY = "AIzaSyDfr1TqhLR_2Du2xSEYpuVEc00QkylcGGY" # Replace with your key or load from env
LARK_WEBHOOK_URL = "https://ajobthing.sg.larksuite.com/base/automation/webhook/event/NiHrad5dpwYhfbhEEOOluFIlgYl"
LARK_BEARER_TOKEN = "tgvWvGKQIxlw_OH31yxIJc89" # Replace with your token or load from env

genai.configure(api_key=GEMINI_API_KEY)

# --- FastAPI App ---
app = FastAPI(
    title="Automated Monitoring AI",
    description="An API to analyze product metrics and generate alerts using AI.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# --- Helper Functions ---
def analyze_data_with_gemini(data: str):
    """
    Analyzes the provided data using the Gemini API to find anomalies.
    """
    model = genai.GenerativeModel('gemini-pro')
    prompt = f"""
    You are an expert Product Analyst. Your task is to analyze the following daily metrics data and identify any significant anomalies.
    A significant anomaly is defined as a drop of 15% or more compared to the previous day's numbers.

    Analyze the data provided below. The data is in CSV format.
    - The first row is the header.
    - The first column is the metric name.
    - Subsequent columns represent dates or periods. Assume the last column is "Today" and the second to last is "Yesterday".

    Your response MUST be a JSON object with two fields:
    1. "issue_detected": a boolean (true if an anomaly is found, otherwise false).
    2. "details": a string. If no issue is detected, it should say "No significant anomalies detected.". If an issue is detected, provide a concise summary of the anomaly (e.g., "Metric 'Daily Active Users' dropped by 25% from 1000 to 750.").

    Here is the data:
    ---
    {data}
    ---
    """
    try:
        response = model.generate_content(prompt)
        # Assuming the model returns a JSON string in its response text
        return response.text
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        raise HTTPException(status_code=500, detail="Failed to analyze data with AI.")


def create_issue_and_notify(details: str):
    """
    Creates an issue ticket via Lark webhook.
    """
    headers = {
        "Authorization": f"Bearer {LARK_BEARER_TOKEN}",
        "Content-Type": "application/json",
    }
    # The payload structure depends on what your Lark Base expects.
    # This is a sample payload. You might need to adjust it.
    payload = {
        "event": {
            "type": "record.created",
            "record": {
                "fields": {
                    "Issue Title": "Automated AI Alert: Metric Anomaly Detected",
                    "Details": details,
                    "Status": "Open",
                    "Priority": "High"
                }
            }
        }
    }
    try:
        response = requests.post(LARK_WEBHOOK_URL, json=payload, headers=headers)
        response.raise_for_status()  # Raise an exception for bad status codes
        return {"status": "success", "lark_response": response.json()}
    except requests.exceptions.RequestException as e:
        print(f"Error sending notification to Lark: {e}")
        raise HTTPException(status_code=500, detail="Failed to send notification.")


# --- API Endpoints ---
@app.post("/api/upload-and-analyze")
async def upload_and_analyze(file: UploadFile = File(...)):
    """
    Accepts a file upload, analyzes it with Gemini, and triggers alerts if needed.
    """
    if not file.filename.endswith(('.csv', '.txt')):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a CSV or TXT file.")

    try:
        content_bytes = await file.read()
        content_string = content_bytes.decode('utf-8')

        # Analyze data with Gemini
        analysis_result_json_str = analyze_data_with_gemini(content_string)

        # Clean the response from Gemini to make it valid JSON
        # Gemini might return the JSON string wrapped in ```json ... ```
        if "```json" in analysis_result_json_str:
            analysis_result_json_str = analysis_result_json_str.split("```json")[1].split("```")[0].strip()

        import json
        analysis_result = json.loads(analysis_result_json_str)


        if analysis_result.get("issue_detected"):
            # If an issue is detected, create a ticket and notify
            notification_result = create_issue_and_notify(analysis_result.get("details"))
            return {
                "message": "Analysis complete. Issue detected and notification sent.",
                "analysis": analysis_result,
                "notification": notification_result
            }
        else:
            # If no issue is detected
            return {
                "message": "Analysis complete. No issues detected.",
                "analysis": analysis_result
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Automated Monitoring AI Backend"}
