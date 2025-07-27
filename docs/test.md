4. Test Each Tab
📂 Project Context Tab
Enter PRJ123 in the input field

Click Fetch Project Context

✅ It should display JSON like:

json
Copy
Edit
{
  "project_id": "PRJ123",
  "project_name": "AI Agent POC",
  "phase": "execution",
  "stakeholders": [
    {"name": "Alice", "role": "Product Owner", "email": "alice@example.com"},
    {"name": "Bob", "role": "Tech Lead", "email": "bob@example.com"}
  ],
  ...
}
🧠 Agent Memory Tab
Enter PRJ123

Click Fetch Agent Memory

✅ It should list 2 memory records:

One for a meeting

One for a user story

📊 Performance Monitor Tab
✅ You’ll already see simulated latency like:

java
Copy
Edit
Avg Latency = 2300 ms  
Failure Rate = 33%  
✅ Model performance OK
If you want to simulate an alert:

Modify main_dashboard.py to record a very slow response:

python
Copy
Edit
monitor.record_response(4500, success=False)  # simulate failure
Then refresh → ✅ You’ll see:

java
Copy
Edit
🚨 ALERT: Model performance degraded!
📊 Avg Latency = 3600ms | Failure Rate = 50%
⚠️ Alerts Test Tab
Click Send Test Teams Alert

✅ Since you’re in Local Mode → it should print:

csharp
Copy
Edit
🚨 [MOCK ALERT] No TEAMS_ALERT_WEBHOOK set. This is a simulated alert:
🚨 ALERT: Model performance degraded! ...
Later, if you add a real webhook, it will post a real message to Teams.

✅ 5. Example Test Flow
Here’s a mini test plan you can follow:

Step	Action	Expected Result
1	Run create_mock_data.py	Creates PRJ123_context.json + PRJ123_memory.json
2	Run streamlit run ui/main_dashboard.py	Streamlit dashboard opens
3	Enter PRJ123 in Project Context tab	Shows full project JSON
4	Enter PRJ123 in Agent Memory tab	Shows meeting + user story
5	Go to Performance Monitor tab	Shows avg latency + failure rate
6	Click Test Alert in Alerts tab	Prints Mock Alert message

✅ If all these work → your POC is fully functional in Local Mode

✅ (Optional) Advanced Test
If you later add Azure credentials in .env.dev:

It will auto-switch to Cosmos DB

Streamlit will fetch real Azure Cosmos DB data

Alerts will post to real Teams channel

✅ Summary
Generate mock data → PRJ123

Run Streamlit → see UI

Fetch Project Context + Memory

Check Performance Metrics

Trigger Mock Alert

Since you can’t connect to Microsoft Teams right now (no Azure AD access, no webhook), we’ll run everything in Local Mock Mode so you can still test the POC without needing Teams.

Here’s what will happen in Local Mode:
✅ No Azure login required
✅ Cosmos DB → replaced with local JSON files
✅ Teams Webhook → replaced with simulated alerts (printed)
✅ Streamlit Dashboard still works fully

✅ What Happens in Local Mode?
When TEAMS_ALERT_WEBHOOK is empty in .env.dev, the alert function will just print a mock message instead of sending to Teams. Example:

csharp
Copy
Edit
🚨 [MOCK ALERT] No TEAMS_ALERT_WEBHOOK set. This is a simulated alert:
🚨 ALERT: Model performance degraded!
📊 Avg Latency = 3500ms | Failure Rate = 66.67%
So you can test alerts locally without actually hitting Teams.

✅ How to Fully Test Without Teams
1️⃣ Leave Teams Webhook empty in config/.env.dev

env
Copy
Edit
TEAMS_ALERT_WEBHOOK=
2️⃣ Run create_mock_data.py to generate mock project data

bash
Copy
Edit
python create_mock_data.py
✅ This will create local_mock_db/PRJ123_context.json and PRJ123_memory.json

3️⃣ Run Streamlit dashboard

bash
Copy
Edit
streamlit run ui/main_dashboard.py
4️⃣ In the UI:

Project Context Tab → Enter PRJ123 → Should show project JSON

Agent Memory Tab → Enter PRJ123 → Should show meeting + user story

Performance Monitor Tab → Should show avg latency + failure rate

Alerts Tab → Click Send Test Teams Alert → Should print a mock alert

✅ No Teams connection needed – it just simulates the alert.

✅ Example Test Output
When you click Send Test Teams Alert in Local Mode, you’ll see in terminal:

yaml
Copy
Edit
🚨 [MOCK ALERT] No TEAMS_ALERT_WEBHOOK set. This is a simulated alert:
🚨 ALERT: Model performance degraded!
📊 Model Health: Avg Latency=3500.00ms | Failure Rate=50.00%
This proves the alert system works but just isn’t sending to Teams yet.

✅ When You Later Get Teams Access
Generate a Teams Incoming Webhook

Put it in .env.dev like:

env
Copy
Edit
TEAMS_ALERT_WEBHOOK=https://outlook.office.com/webhook/your-real-url
Restart Streamlit → Now real alerts will post to Teams.

✅ So What’s Next?
You can still test everything:

✅ Project Context & Memory → Local JSON
✅ Streamlit Dashboard → Fully works
✅ Performance Monitor → Simulates degraded performance
✅ Alerts → Mock alerts printed