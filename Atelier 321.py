
import pymongo

# STEP 0: Connection
# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["pythonlearning"]
collection = db["Students"] # Note: Text specifically asked for "Student" with capital S
print("Connected to MongoDB.")

# STEP 1: Insert Ahmed
# Insert a student into the students collection: {"student_id": 101, "name": "Ahmed", "major": "Computer Science"}
student_ahmed = {"student_id": 101, "name": "Ahmed", "major": "Computer Science"}
collection.insert_one(student_ahmed)
print("Student Ahmed added.")

# STEP 2: Find Ahmed
# Find the student (searching by name) and print their student_id and major.
found_student = collection.find_one({"name": "Ahmed"})
if found_student:
    print(f"Found: ID={found_student['student_id']}, Major={found_student['major']}")
    print("Student added and found.")

# STEP 3: Insert Samira
# Inserts another student {"student_id": 102, "name": "Samira", "major": "Physics"}
student_samira = {"student_id": 102, "name": "Samira", "major": "Physics"}
collection.insert_one(student_samira)
print("Student Samira added.")

# STEP 4: Print List
# Prints the new student list.
print("\n Current List after adding Samira")
for doc in collection.find():
    print(doc)

# STEP 5: Update Samira
# Updates Physics to Electronics for student Samira.

#collection.update_one({"name": "Samira"}, {"$set": {"major": "Electronics"}})
#print("\n Updated Samira's major to Electronics.")

# STEP 6: Print List
# Prints the updated student list.
print("\n Current List after update")
for doc in collection.find():
    print(doc)

# STEP 7: Insert Amine
# Inserts another student {"student_id": 103, "name": "Amine", "major": "Chemistry"}
student_amine = {"student_id": 103, "name": "Amine", "major": "Chemistry"}
collection.insert_one(student_amine)
print("Student Amine added.")

# STEP 8: Print List
# Prints the student list.
print("\ Current List after adding Amine")
for doc in collection.find():
    print(doc)

# STEP 9: Remove Amine
# Removes the record 103 just created.
collection.delete_one({"student_id": 103})
print("Record 103 removed.")

# STEP 10: Final Print
# Prints the updated student list
print("\ Final List")
for doc in collection.find():
    print(doc)
