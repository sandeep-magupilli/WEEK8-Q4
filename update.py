student = {
   "name": "Sandeep",
   "roll": 101,
   "branch": "CSE"
}

print("Original Dictionary:", student)


student["marks"] = 95
print("\nAfter adding 'marks':", student)


student["branch"] = "ECE"
print("\nAfter updating 'branch':", student)

student.update({"semester": 5, "roll": 102})
print("\nAfter using update():", student)

