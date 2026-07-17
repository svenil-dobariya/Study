# Candy Distribution Problem - Greedy Algorithm 
# DAA Practical

def min_candies(ratings):    
    n = len(ratings)   
    candies = [1] * n  # Step 1: give every child 1 candy

    # Step 2: Left to Right pass    
    for i in range(1, n):        
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    #  Step 3: Right to Left pass    
    for i in range(n - 2, -1, -1):        
        if ratings[i] > ratings[i + 1]:            
            candies[i] = max(candies[i], candies[i + 1] + 1)

    # Step 4: Add up all candies    
    total = sum(candies)    
    return total, candies

if __name__ == "__main__":    
    ratings = [1, 0, 2, 2, 3]     # <-- change these numbers to test other cases    
    total, candies = min_candies(ratings)    
    print("Ratings :", ratings)    
    print("Candies :", candies)    
    print("Minimum total candies required =", total)