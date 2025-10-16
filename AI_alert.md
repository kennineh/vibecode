Project Specification

1. Background & Problem
What's the problem? 
As a Product Manager myself, I need to manually check the product metrics dashboard manually for a daily product health check. Based on the data presented, I need to identify if there is an issue - which is when there is an unusual drop in daily average numbers. Sometimes, there are so many metrics that we may have miss it out, losing valuable time that could be spent to fix it on time.
When I do identify the problem, I need to create an issue ticket and have it assigned to a team member in order to investigate it. This is a tedious and time consuming task
2. Goals & Success Metrics
Primary Goal: 
1. Automate daily health checks based on the Product Metric dashboard built by myself
2. Automate issue ticket creation IF there is an issue detected
3. Automate assignment of issue ticket
Success looks like:
- WHEN the AI perform a daily health check on the data from the previous day, THEN it can report an issue if the data has a significant drop against the daily average historical numbers
3. Project Overview
Project Name: 
Automate daily product health check with AI

Description: 
Target Users: Wai Ken, the Product Manager for Employer BU

4. What It Should Do
Core Features
[] Feature 1: User can upload a file containing the data of the previous day using the UI created
[] Feature 2: User can click a button to start the analysis of the file to perform the daily health check task to check for issues
[] Feature 3: User can click a button to generate an issue ticket IF there is an issue detected

User Actions
1. User can upload a file using the UI
2. User can click a button to trigger a prompt to Google Gemini to perform analysis on the file
3. WHEN the analysis is completed and an issue is detected, THEN 
  1. allow user to click a button to generate an issue ticket. ELSE show no issue detected message
  2. Trigger the webhook below to store data in Lark base
URL: https://ajobthing.sg.larksuite.com/base/automation/webhook/event/NiHrad5dpwYhfbhEEOOluFIlgYl
Bearer token: tgzWvGKQIxlw_OH31yxIJc89

5. How It Should Look
Visual Style: 
Clean, modern, and minimalist. Focus on clarity and ease of use.

Colors: 
- Primary: A calming blue (e.g., #3B82F6)
- Secondary: A neutral gray (e.g., #6B7280)
- Accent (for buttons): A slightly brighter blue (e.g., #2563EB)
- Background: White or a very light gray (e.g., #F9FAFB)

Layout: 
A single-page dashboard layout.
- Header with the project name.
- A main content area with a file upload section.
- A section to display results and action buttons.
- A footer with minimal information.

Key Pages/Sections
- **File Upload Section:** A clear drag-and-drop area or a button to select a file.
- **Analysis Results Section:** Displays the status of the analysis (e.g., "No issues found" or a summary of the detected issue).
- **Action Section:** Contains buttons like "Analyze" and "Create Issue Ticket".


6. Technical Requirements
Deployment: Netlify or Vercel (choose one or let AI recommend)

Works on: Both computers and mobile phones

API:
- Google Gemini API: To be used for analyzing the data and generating issue tickets. The API key should be stored securely (e.g., as an environment variable) and not hardcoded in the application.
  - `GEMINI_API_KEY="AIzaSyDfr1TqhLR_2Du2xSEYpuVEc00QkylcGGY"`

Data Storage: 
1. WHEN the analysis is completed and an issue is detected, THEN trigger the webhook below to store data in Lark base
URL: https://ajobthing.sg.larksuite.com/base/automation/webhook/event/NiHrad5dpwYhfbhEEOOluFIlgYl
Bearer token: tgzWvGKQIxlw_OH31yxIJc89
2. Log any activity data

Note: You don't need to choose specific technologies (like React, HTML, etc.). The AI will help you choose based on your project needs. Just focus on describing WHAT you want to build.

7. Example Scenarios
Scenario 1: 
The user uploads a file with normal daily metrics. The user clicks "Analyze". The app shows a message "No issues detected."

Scenario 2: 
The user uploads a file with a significant drop in a key metric. The user clicks "Analyze". The app shows a message "Issue detected: 20% drop in daily active users." and enables the "Create Issue Ticket" button. The user clicks the button, and a new issue is created in the issue tracker, and data is sent to Lark base.

8. Content & Copy
Key Headlines:
- Automated Product Health Check
- AI-Powered Anomaly Detection

Call-to-Action Buttons:
- Upload Data File
- Analyze Metrics
- Create Issue Ticket

Other Important Text:
- "Upload your daily metrics file to get started."
- "Analyzing your data..."
- "No issues detected."
- "Issue detected! See details below."
- "Issue ticket created successfully."

9. Out of Scope (Not Included)
- User authentication and multiple user accounts.
- Historical data visualization and trend analysis.
- Customizable alert thresholds and notification channels.
- Real-time data streaming and analysis.
