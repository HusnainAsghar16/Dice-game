import random
import string

# --- Setup and Inputs ---
name1 = input("Enter Player 1 name: ").strip()
roll_num1 = input("Enter Player 1 roll number: ").strip()
name2 = input("Enter Player 2 name: ").strip()
roll_num2 = input("Enter Player 2 roll number: ").strip()

name = [name1, name2]
score1 = 0
score2 = 0

# --- Pre-compute Player 1 Stats ---
roll_str1 = str(roll_num1).zfill(2)
target_sum1 = int(roll_str1[-1]) + int(roll_str1[-2])
bonus_n1 = int(roll_str1[-1])
last_char1 = name1.strip()[-1].lower()
index_chr1 = string.ascii_lowercase.index(last_char1) + 1 

# --- Pre-compute Player 2 Stats ---
roll_str2 = str(roll_num2).zfill(2)
target_sum2 = int(roll_str2[-1]) + int(roll_str2[-2])
bonus_n2 = int(roll_str2[-1])
last_char2 = name2.strip()[-1].lower()
index_chr2 = string.ascii_lowercase.index(last_char2) + 1 

def play(rounds):
    global score1, score2
    for i in range(1, rounds + 1):
        print(f"\n{'='*45}")
        input(f"   ROUND {i} of {rounds} — Press Enter to start")
        print(f"{'='*45}")

        for n in name:
            print(f"\n-- {n.capitalize()}'s Turn --")
            
            for j in range(1, 3): # Two rolls per turn
                d1 = random.randint(1, 6)
                d2 = random.randint(1, 6)
                current_roll_sum = d1 + d2  

                print(f"  Roll {j}: Dice {d1} + {d2} = (Total: {current_roll_sum})")

                if n == name1:
                    score1 += current_roll_sum
                    
                    # Rule 4: Quadratic Bonus
                    if d1 == d2 and ((current_roll_sum**2)-(4*current_roll_sum)) == 0:
                        print(f"  ★ Rule 4: New roll granted (Discriminant is Zero!)")
                        new_roll = random.randint(1, 6)
                        print(f"    Extra die: {new_roll} bonus points.")
                        score1 += new_roll

                    # Rule 2: ID Match
                    if current_roll_sum == target_sum1:
                        score1 += bonus_n1
                        print(f"  ★ Rule 2: +{bonus_n1} pts (Sum matches ID target {target_sum1})")
                        
                    # Rule 3: Name Index Match
                    if current_roll_sum == index_chr1:
                        score1 += 5
                        print(f"  ★ Rule 3: +5 pts (Sum matches Name index {index_chr1})")

                else: # Player 2
                    score2 += current_roll_sum      
                    
                    # Rule 4: Quadratic Bonus
                    if d1 == d2 and ((current_roll_sum**2)-(4*current_roll_sum)) == 0:
                        print(f"  ★ Rule 4: New roll granted (Discriminant is Zero!)")
                        new_roll = random.randint(1, 6)
                        print(f"    Extra die: {new_roll} bonus points.")
                        score2 += new_roll      

                    # Rule 2: ID Match
                    if current_roll_sum == target_sum2:
                        score2 += bonus_n2
                        print(f"  ★ Rule 2: +{bonus_n2} pts (Sum matches ID target {target_sum2})")
                        
                    # Rule 3: Name Index Match
                    if current_roll_sum == index_chr2:
                        score2 += 5
                        print(f"  ★ Rule 3: +5 pts (Sum matches Name index {index_chr2})")

    # --- Game Conclusion ---
    print(f"\n{'='*45}")
    print(f"   FINAL SCORE TALLY")
    print(f"   {name1}: {score1} points")
    print(f"   {name2}: {score2} points")
    print(f"{'='*45}")

    if score1 > score2:
        return f"🏆 Congratulations! {name1.capitalize()} wins."
    elif score1 < score2:
        return f"🏆 Congratulations! {name2.capitalize()} wins."
    else:
        print("\n--- TIE BREAKER! ---")
        while score1 == score2:
            input(f"   {name1}, press Enter to roll...")
            r1 = random.randint(1, 6)
            input(f"   {name2}, press Enter to roll...")
            r2 = random.randint(1, 6)
            
            print(f"   {name1} rolled {r1} | {name2} rolled {r2}")
            if r1 > r2:
                score1 += r1 
                return f"🏆 {name1.capitalize()} WINS the Tie-Breaker!"
            elif r2 > r1:
                score2 += r2
                return f"🏆 {name2.capitalize()} WINS the Tie-Breaker!"
            else:
                print("   Still tied! Rolling again...")

# --- Run the Game ---
result = play(5)
print(f"\n{result}\n")