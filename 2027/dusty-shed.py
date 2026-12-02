# day 1

from pathlib import Path

def product_of_top_three_most_common_ids():
    # input
    ids = [int(value) for value in (Path(__file__).parent / "inputs" / "day01.txt").read_text().split()]

    # im basically given a long list of integers and need to find the top 3 most common numbers
    # each to solve this would just be putting them all in a map and then finding the 3 top most values and return 
    # each key related and then multiply them together to get final answer

    seen = {}

    total = 1


    for i in range(len(ids)):
        # check if the number is already in the map, if it is then increment the value by 1, if not then add it to the map with a value of 1
        if ids[i] in seen:
            seen[ids[i]] += 1
        else:
            seen[ids[i]] = 1

        # find the top 3 
        # we want .items() to find the key and value pairs 
        # reverse=True to sort in descending order
        # we want to slice the list to get the top 3
    top_3 = sorted(seen.items(), key=lambda x: x[1])[:3]

    # loop through the top 3 and multiply the keys together to get the final answer
    for key, value in top_3:
        total *= key
        
    return total


if __name__ == "__main__":
    print(product_of_top_three_most_common_ids())
        
    

    
