#猜數字遊戲
import random
def guess_number_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    print("歡迎來到猜數字遊戲！我已經選好了一個1到100之間的數字。")
    
    while True:
        user_input = input("請輸入你猜的數字（或輸入'q'退出遊戲）：")
        
        if user_input.lower() == 'q':
            print(f"遊戲結束！正確的數字是 {number_to_guess}。")
            break
        
        try:
            guessed_number = int(user_input)
            attempts += 1
            
            if guessed_number < number_to_guess:
                print("太小了！再試一次。")
            elif guessed_number > number_to_guess:
                print("太大了！再試一次。")
            else:
                print(f"恭喜你！你猜對了，數字就是 {number_to_guess}。你總共猜了 {attempts} 次。")
                break
        except ValueError:
            print("請輸入一個有效的數字或'q'退出遊戲。")
if __name__ == "__main__":
    guess_number_game()
    

