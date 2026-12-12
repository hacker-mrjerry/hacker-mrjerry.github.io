# Program 10: Five commonly used dictionary methods
student = {"name": "Asha", "age": 19}
print(student.keys())          # all the labels
print(student.values())        # all the values
print(student.items())         # label and value pairs
print(student.get("age"))      # get the value for a label
student.update({"marks": 88})  # add a new label and value
print(student)
