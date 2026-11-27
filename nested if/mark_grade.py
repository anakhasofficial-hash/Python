# wap to get the mark of the student
# if the mark above 90 "A"
# if the mark above 75 and less than or equal to 90 "B"
# if the mark is 60 or above and less than or equal to 75 "C"
# less than 60 "failed"



mark = int(input("enter the mark: "))

if mark >= 0 and mark <= 100:

    if mark > 90:

        print("you scored A grade")

    elif mark > 75 and mark <= 90 :

        print("you scored B grade")

    elif mark >= 60 and mark <= 75:

        print("you scored C grade")

    else:

        print("failed")

else:

    print("invalid input")
    