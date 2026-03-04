import json

# load old memo
with open("../outputs/memo_v1.json", "r") as file:
    memo = json.load(file)

# simulate onboarding update
memo["business_hours"] = "Monday to Friday 9 AM to 5 PM PST"

memo["emergency_routing"] = "Transfer to dispatcher"

memo["transfer_timeout"] = "60 seconds"

# save updated memo
with open("../outputs/memo_v2.json", "w") as file:
    json.dump(memo, file, indent=4)

print("Memo updated to v2")


# create updated agent

agent = {
    "agent_name": memo["company_name"] + " AI Receptionist",
    "voice_style": "professional",
    "version": "v2",
    "business_hours": memo["business_hours"],
    "services_supported": memo["services_supported"],
    "emergency_definition": memo["emergency_definition"],
    "emergency_routing": memo["emergency_routing"],
    "transfer_timeout": memo["transfer_timeout"]
}

with open("../outputs/agent_v2.json", "w") as file:
    json.dump(agent, file, indent=4)

print("Agent v2 created successfully!")