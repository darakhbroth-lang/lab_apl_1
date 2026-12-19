age = 20
is_register = True

meets_age_requirement = age >= 18
is_eligible = meets_age_requirement and is_register
meets_any_requirement = meets_age_requirement or is_register
not_registered = not is_register

print("Meets age requirement : " , meets_age_requirement)
print("Is registered : " , is_register)
print("Eligible : " , is_eligible)
print("Meets Any requirement: " , meets_any_requirement)
print("Not registered : " , not is_register)