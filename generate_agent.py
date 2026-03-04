import json

# read memo file
with open("../outputs/memo_v1.json", "r") as file:
    memo = json.load(file)

agent = {
    "agent_name": memo["company_name"] + " AI Receptionist",
    "voice_style": "professional",
    "version": "v1",

    "system_prompt": """
You are an AI receptionist.

During business hours:
1. Greet the caller politely
2. Ask the reason for the call
3. Collect caller name and phone number
4. Route the call or transfer to staff
5. If transfer fails collect details and assure follow up
6. Ask if they need anything else before ending

After hours:
1. Greet caller
2. Ask if the issue is an emergency
3. If emergency collect name, number and address immediately
4. Attempt transfer to emergency contact
5. If transfer fails assure quick follow up
6. If not emergency collect details for next business day
""",

    "business_hours": memo["business_hours"],
    "services_supported": memo["services_supported"],
    "emergency_definition": memo["emergency_definition"]
}

with open("../outputs/agent_v1.json", "w") as file:
    json.dump(agent, file, indent=4)

print("Agent v1 created successfully!")