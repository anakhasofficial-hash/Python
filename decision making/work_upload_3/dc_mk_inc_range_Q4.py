# online exam result system

# 100 : perfect score
# 75-99:(inc) passed with distinction
# 50-74: (inc) passed
# 35-49: (inc) re-appear
# below 35 : failed

xam_score = int(input("enter your xam score: "))

if xam_score == 100:

    print("Perfect score")

elif xam_score >= 75:

    print("Passed with distinction")

elif xam_score >= 50:

    print("passed")

elif xam_score >= 35:

    print("Re-appear")

else:
    
    print("failed")
    