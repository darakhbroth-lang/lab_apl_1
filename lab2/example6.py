score = 75
passing_score = 50
maximum_score = 100

is_passed = score >= passing_score
is_perfect = score == maximum_score
is_fail = score < passing_score

print("Student Score : " , score)
print("Pass : " , is_passed)
print("Fail : " , is_fail)
print("Perfect : " , is_perfect)