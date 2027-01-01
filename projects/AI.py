# EXPERIMENT 5.2 - Study Buddy App
student = { 
"name": "Priya",
"last_topic": "Probability",
"weak_topic": "Probability",
"last_marks": "4/10"
}
def study_buddy():
print(f"Hi {student['name']}!") 
print(f"Last time we studied {student['last_topic']}.")
print(f"You got {student['last_marks']} in {student['weak_topic']}.") 
print(f"Shall we revise {student['weak_topic']} again today?")
study_buddy()
# Update after new session 
student["last_topic"] = "MCP Server"
student["last_marks"] = "8/10" 
print("\n--- After New Session ---") 
study_buddy()
