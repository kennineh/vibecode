# Project Specification

## 1. Background & Problem
**What's the problem?** [Describe the problem or pain point this project solves]
No time to review and monitor all product metrics vs T-1 to identify any issues on a daily basis

**Who has this problem?** [Identify the target users/audience experiencing this problem]
Me, team, BU lead and stakeholders

**Current situation:** [Explain what happens now without this solution]
Manually referesh superset and check each metrics vs previous day

## 2. Goals & Success Metrics
**Primary Goal:** [Main objective of this project in one sentence]
- daily health check and proactive monitoring
- scheduled updates or report on product health on a daily basis
- triage:
    - how critical is the issue?
    - recommendation of action items
- ticket created for action item

**Success looks like:**
- [Measurable outcome 1 - e.g., number of users, conversions, engagement]
- number of issues related to metric drop trends identified on daily basis
- number of tickets created from the issue

## 3. Project Overview
**Project Name:** [Name of your project]
Automated Proactive Monitoring and Resolution of Product Metrics

**Description:** [1-2 sentences describing what this project does]
- remove reliance on human to manually monitor product
- remove human error on detecting drop in metric numbers
- automated issue creation

**Target Users:** [Who will use this?]
All the PMs

## 4. What It Should Do
### Core Features
- send notifications to Lark 
- create word document containing details of the ticket created

### User Actions
- **Configure:** PMs can configure which metrics to monitor and set the thresholds for what constitutes a significant drop.
- **View Dashboard:** A simple web interface for PMs to view the history of alerts and the status of ongoing issues.
- **Manual Trigger:** Ability to manually trigger a health check for a specific metric.

## 5. How It Should Look
**Visual Style:** Professional, clean, and data-focused.
**Colors:** A simple palette of blues and grays, with status indicators in green (OK), yellow (Warning), and red (Critical).
**Layout:** A dashboard layout with key metrics and recent alerts displayed prominently.
### Key Pages/Sections
- **Dashboard:** Main view showing a summary of the last 24 hours, including any triggered alerts.
- **Metric Configuration:** A page where users can add, edit, or remove metrics to be monitored and define alert thresholds.
- **Alert History:** A searchable and filterable log of all past alerts.

## 6. Technical Requirements
**Backend Service:** A backend service (e.g., written in Python or Node.js) that contains the core logic.
**Data Source Integration:** API integration with Superset to fetch product metrics.
**Scheduled Jobs:** A daily cron job or a serverless function on a schedule (e.g., using AWS EventBridge).
**Lark Integration:** Use Lark's API or webhooks to send formatted notifications to specific channels.
**Ticketing System Integration:** API integration with a ticketing system (e.g., Jira) to create issues automatically.
**Document Generation:** A library to programmatically create Word documents (.docx).
**Deployment:** A serverless platform like AWS Lambda or Google Cloud Functions for the backend logic, which is cost-effective for scheduled tasks.
**Works on:** The notification will be on Lark (mobile and desktop). The dashboard will be a responsive web page accessible on both computers and mobile phones.
**Data Storage:** A database (e.g., PostgreSQL) to store metric configurations, alert history, and trend data.

**Note:** You don't need to choose specific technologies (like React, HTML, etc.). The AI will help you choose based on your project needs. Just focus on describing WHAT you want to build.

## 7. Example Scenarios
**Scenario 1 (Automated Health Check):**
- At 8:00 AM daily, the system automatically runs the health check.
- It fetches the key product metrics from the Superset dashboard.
- It detects a 20% drop in "Daily Active Users" compared to the previous day.
- The system classifies this as a "Critical" issue based on pre-defined rules.
- It creates a new ticket in Jira with the title "Critical Drop in Daily Active Users" and a description containing the details.
- It sends a message to the #product-alerts channel in Lark: "🚨 Critical Alert: Daily Active Users dropped by 20%. Jira ticket created: [link to ticket]".
- A word document is generated with the ticket details and stored.

**Scenario 2 (User Manually Checks a Metric):**
- A PM is concerned about the "Add to Cart" rate after a recent release.
- The PM goes to the monitoring dashboard and triggers a manual refresh for the "Add to Cart" metric.
- The system fetches the latest data, compares it, and shows a "No significant change" status.

## 8. Content & Copy
**Key Headlines:**
- Daily Product Metrics Health Report
- Automated Issue Detection
**Call-to-Action Buttons:**
- View Dashboard
- Configure Alerts
**Other Important Text:**
- **Lark Notification (Critical):** "🚨 **Critical Alert:** Metric '[Metric Name]' has dropped by [X]% vs. T-1. A ticket has been created: [Link to Ticket]."
- **Lark Notification (Warning):** "⚠️ **Warning:** Metric '[Metric Name]' has dropped by [Y]% vs. T-1. Please investigate."

## 9. Out of Scope (Not Included)
- Advanced trend analysis or predictive forecasting.
- Automated root cause analysis (i.e., the system won't try to figure out *why* the metric dropped).
- User authentication for the dashboard (for the first version, it can be internal-only).
- Complex UI with historical data visualization.

