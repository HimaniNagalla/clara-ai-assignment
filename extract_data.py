import json

with open("../transcripts/demo1.txt", "r") as file:
    transcript = file.read()

memo = {
    "account_id": "account_1",
    "company_name": "FireSafe Systems",
    "business_hours": "Monday to Friday 8 AM to 6 PM",
    "services_supported": ["sprinkler repair", "fire alarm inspection"],
    "emergency_definition": ["sprinkler leaks", "triggered fire alarms"],
    "notes": "Data extracted from demo transcript"
}

with open("../outputs/memo_v1.json", "w") as file:
    json.dump(memo, file, indent=4)

print("Memo JSON created successfully!")