import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()
conversation_history= []
user_name= input("Enter your name: ")
while True:
    user_input= input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()
    if not user_input:
        print(f"{Fore.RED}Please enter some text or a valid command.{Style.RESET_ALL}")
        continue
    if user_input.lower() == "exit":
        print(f"\n{Fore.BLUE} Existing Sentiment Spy. Farewell, Agent {user_name}! {Style.RESET_ALL}")
        break
    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"\n{Fore.BLUE} All conversation history cleared!{Style.RESET_ALL}")
        continue
    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No Conversation History Yet.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} Conversation History: {Style.RESET_ALL}")
            for idx, (text, polarity, sentimentt_type) in enumerate(conversation_history, start= 1):
                if sentimentt_type == "Positive":
                    color= Fore.GREEN
                    emoji= "😊" 
                elif sentimentt_type == "Negative":
                    color= Fore.RED
                    emoji= "😢"
                else:
                    color= Fore.YELLOW
                    emoji= "😐"
                print(f"{idx}. {color}{emoji} {text}" f"(Polarity: {polarity: .2f}, {sentiment_type}){Style.RESET_ALL}")
        continue
    polarity= TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
      sentimentt_type= "Positive"
      color= Fore.GREEN
      emoji= "😊"
    elif polarity < -0.25:
      sentimentt_type= "Negative"
      color= Fore.RED
      emoji= "😢"
    else:
      sentiment_type = "Neutral"
      color = Fore.YELLOW
      emoji = "😐"

conversation_history.append((user_input, polarity, sentiment_type))

print(f"{color}{emoji} {sentiment_type} sentiment detected! "
      f"(Polarity: {polarity:.2f}){Style.RESET_ALL}")