# Ask the user if it is raining and convert their answer to lower case 
#so it doesn’t matter what case they type it in. If they answer “yes”, 
#ask if it is windy. If they answer “yes” to this second question, 
#display the answer “It is too windy for an umbrella”, otherwise 
#display the message “Take an umbrella”. If they did not answer yes 
#to the first question, display the answer “Enjoy your day”.


is_rainy = input("is it raining: ")

if is_rainy == "yes":

    is_windy = input("is it windy: ")

    if is_windy == "yes":

        print("it is too windy to take an umbrella")

    else:

        print("take an umbrella")

else:

    print("enjoy your day")

    