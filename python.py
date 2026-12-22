import time, random
print("----------------------------------------------------------------------\n█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█\n█░░╦─╦╔╗╦─╔╗╔╗╔╦╗╔╗░░█\n█░░║║║╠─║─║─║║║║║╠─░░█\n█░░╚╩╝╚╝╚╝╚╝╚╝╩─╩╚╝░░█\n█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█")
input("this is a ten question trivia game")
input("the rules are as follows")
input("1. you will be prompted with a question and four choices\n2. you must select the NUMBER of one of the choices(Just the number)")
score = 0
qnum = 0
hello = True
lq = [["When was the war of 1812", "1812", "1814", "1700", "1819", "1"],
     ["How long was the hundred year war","100 years","118 years","116 years","129 years","3"],
     ["Who was the leader of Nazi Germany","Adolf Hitler","Stalin","Benito Amilcare Andrea Mussolini","Hideki Tojo","1"],
     ["What is the captital of Switzerland","Bern","Turin","Nice","Nantes","1"],
     ["Which of the following films were directed by James Cameron","Marvel's the Avengers","Titanic","Schindler's list","Big Fish","2"],
     ["Which of the following are not cities","Zzyzx","Saint-Louis-Du-Ha!-Ha!","Hell","Trivia","4"],
     ["What is the chemical sympol for potassium","T","L","K","P","3"],
     ["Peppa Pig is from which country","Canada","United Kingdom","Australia","U.S.A.","2"],
     ["Which of these plays are not credited to Shakespeare","Cymbeline","Troilus and Cressida","Pericles","Antigone","4"],
     ["Which of the following doesn't grow on a tree","Eggplant","Avocado","Pomegranate","Olive","1"],
     ["Which of these Marvel movies are not one of the top 10 highest-grossing films of all time","Avengers: Infinity War","Avengers: Endgame","The Avengers","Spiderman: Brand New Day","3"]]
#all questions are listed above
random.shuffle(lq)
def trivia(q,c1,c2,c3,c4,c):
    while True:
        ans = input("-----------------------------------------------------------------------\n" + q + "?\n"
                          + "-----------------------------------------------------------------------\n"
                          "choose from options below\n"
                          "1." + c1 + "\n" + "2." + c2 + "\n" + "3." + c3 + "\n" + "4." + c4 + "\n"
                          + "-----------------------------------------------------------------------\n").strip()
         
        match ans:
            case "1" | "2" | "3" | "4":
                if c == ans:
                    print("Correct\nʕ•ᴥ•ʔ")
                    time.sleep(0.7)
                    return(True)
                    break
                else:
                    print("wrong\n(ㅠ﹏ㅠ)")
                    time.sleep(0.7)  
                    return(False)
                    break
            case _:
                print("Enter a valid choice number.\n ಠ_ಠ")
                time.sleep(0.7)
while True:
    if qnum < 10:
        if trivia(*lq[qnum]):
            score = score + 1
            qnum += 1
            hello = True
        else:
            print("Thank you for playing got a score of",score)
            break
    else:
        print("Congratulations you got the maximum score of", score)
        break
    
