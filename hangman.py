import random

word_list = [
"apple","banana","orange","mango","grape","peach","pear","plum","cherry","lemon",
"lime","melon","berry","coconut","papaya","pineapple","guava","fig","date","raisin",
"carrot","potato","tomato","onion","garlic","ginger","pepper","cabbage","spinach","lettuce",
"broccoli","cauliflower","pumpkin","radish","turnip","beet","corn","wheat","rice","barley",
"bread","butter","cheese","milk","cream","yogurt","sugar","salt","honey","jam",
"cake","biscuit","cookie","chocolate","candy","icecream","coffee","tea","juice","water",

"river","ocean","lake","pond","stream","island","beach","shore","coast","bay",
"mountain","hill","valley","plain","desert","forest","jungle","swamp","cave","cliff",
"stone","rock","sand","soil","mud","dust","ash","clay","metal","steel",
"iron","copper","silver","gold","diamond","crystal","glass","plastic","rubber","paper",

"book","notebook","pencil","pen","eraser","ruler","marker","chalk","school","college",
"class","lesson","subject","teacher","student","homework","exam","result","degree","study",
"library","science","history","math","physics","chemistry","biology","geography","english","computer",

"computer","laptop","tablet","phone","screen","keyboard","mouse","monitor","printer","camera",
"speaker","microphone","headphone","charger","battery","cable","internet","website","browser","email",
"software","hardware","program","code","script","file","folder","data","memory","storage",
"server","network","signal","router","modem","cloud","system","process","logic","algorithm",

"dog","cat","horse","cow","goat","sheep","pig","camel","donkey","buffalo",
"lion","tiger","leopard","cheetah","wolf","fox","bear","deer","rabbit","squirrel",
"mouse","rat","monkey","gorilla","chimpanzee","zebra","giraffe","elephant","rhino","hippo",
"bird","eagle","sparrow","pigeon","crow","parrot","peacock","owl","duck","swan",
"fish","shark","whale","dolphin","octopus","squid","crab","lobster","shrimp","seal",

"run","walk","jump","climb","swim","fly","crawl","drive","ride","travel",
"eat","drink","cook","bake","read","write","draw","paint","sing","dance",
"think","learn","teach","build","break","fix","open","close","start","stop",
"push","pull","carry","throw","catch","kick","hit","hold","drop","lift",

"happy","sad","angry","calm","excited","tired","sleepy","brave","strong","weak",
"fast","slow","hot","cold","warm","cool","bright","dark","soft","hard",
"smooth","rough","sharp","dull","heavy","light","loud","quiet","clean","dirty",

"city","village","town","street","road","bridge","house","home","room","door",
"window","roof","wall","floor","kitchen","bedroom","bathroom","garden","garage","balcony",
"market","shop","store","mall","office","factory","school","hospital","library","station",

"car","truck","bus","train","plane","boat","ship","cycle","bicycle","motor",
"engine","wheel","brake","clutch","gear","mirror","helmet","seat","belt","fuel",

"time","day","night","morning","evening","week","month","year","today","tomorrow",
"yesterday","clock","watch","hour","minute","second","moment","future","past","present",

"sun","moon","star","planet","space","sky","cloud","rain","storm","thunder",
"lightning","wind","snow","ice","fog","heat","cold","weather","season","climate",

"red","blue","green","yellow","orange","purple","pink","brown","black","white",
"circle","square","triangle","rectangle","line","point","angle","curve","shape","pattern",

"game","sport","play","score","team","match","player","coach","referee","trophy",
"ball","bat","goal","net","court","field","track","race","speed","power",

"music","song","sound","voice","tune","beat","rhythm","melody","guitar","piano",
"violin","drum","flute","trumpet","band","concert","stage","dance","movie","film",

"actor","director","camera","scene","script","story","plot","character","hero","villain",
"comic","novel","poem","essay","article","news","media","radio","television","channel",

"food","meal","breakfast","lunch","dinner","snack","taste","flavor","spice","sweet",
"sour","salty","bitter","fresh","hot","cold","boil","fry","grill","steam",

"health","body","brain","heart","lung","muscle","bone","blood","skin","nerve",
"doctor","nurse","clinic","medicine","tablet","syrup","vaccine","injury","pain","cure",

"money","coin","note","bank","account","salary","income","expense","profit","loss",
"price","cost","cheap","expensive","value","trade","market","business","company","job",

"friend","family","parent","mother","father","brother","sister","child","baby","adult",
"person","people","group","team","leader","member","crowd","public","private","social",

"idea","thought","dream","goal","plan","hope","fear","trust","belief","logic",
"truth","fact","reason","choice","option","decision","result","success","failure","effort"
]


def main():
    chosen_word = random.choice(word_list)
    placeholder = "_"*len(chosen_word)
    game_over = False
    correct_letter = []
    lives = 6

    print(placeholder)

    while not game_over:
        print(f"You have {lives} lives left")
        guess = input("guess a letter: ").lower()
        display = ""
        
        for letter in chosen_word:
            if guess == letter and letter not in correct_letter:
                display += letter
                correct_letter.append(guess)
            elif letter in correct_letter:
                display += letter
            else:
                display += "_"
        
        if guess not in chosen_word:
            print("wrong answer you lost a live")
            lives -= 1
        
        print(display)

        if "_" not in display:
            print("You win!")
            game_over = True
        elif lives == 0:
            print(f"You lost the word was {chosen_word}")
            game_over = True

if __name__ == "__main__":
    main()