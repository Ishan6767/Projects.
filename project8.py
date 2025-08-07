def check_student_enrollment(age):
  """
  Checks if a student can enroll in Raj's class based on age.

  Args:
    age: The age of the student.

  Returns:
    True if the student can enroll, False otherwise.
  """
  if 10 <= age <= 20:
    return True
  else:
    return False

# Example usage:
student_age_1 = 15
student_age_2 = 22
student_age_3 = 9

print(f"Can a student aged {student_age_1} enroll? {check_student_enrollment(student_age_1)}")
print(f"Can a student aged {student_age_2} enroll? {check_student_enrollment(student_age_2)}")
print(f"Can a student aged {student_age_3} enroll? {check_student_enrollment(student_age_3)}")